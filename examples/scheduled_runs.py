# Schedule then cancel without dispatching a device run. Pass an existing test routine ID.
import sys
from datetime import datetime, timezone, timedelta

from mobilerun_sdk import MobilerunSDK
from mobilerun_sdk.types.routines.scheduled_run_list_response import Item


def find_schedule(sdk: MobilerunSDK, flow_id: str, schedule_id: str, *, cancelled: bool = False) -> Item | None:
    # The raw list is one page per call; walk every page until the API reports no next page.
    runs = sdk.api.routines.scheduled_runs
    page = 1
    while True:
        result = runs.list(flow_id, page=page, status="all") if cancelled else runs.list(flow_id, page=page)
        for item in result.items:
            if item.id == schedule_id and (not cancelled or item.status == "cancelled"):
                return item
        if not result.pagination.has_next:
            return None
        page += 1


def scheduled_runs(sdk: MobilerunSDK, flow_id: str) -> Item:
    runs = sdk.api.routines.scheduled_runs
    schedule = runs.create(flow_id, run_at=datetime.now(timezone.utc) + timedelta(minutes=10), payload={}).data
    failed = False
    try:
        if find_schedule(sdk, flow_id, schedule.id) is None:
            raise RuntimeError("Schedule missing from list")
    except BaseException:
        failed = True
        raise
    finally:
        try:
            cancelled = runs.cancel(schedule.id, flow_id=flow_id)
            if cancelled.data.status != "cancelled":
                raise RuntimeError("Schedule was not cancelled")
        except Exception:
            if not failed:
                raise
            print("Schedule cleanup failed for " + schedule.id, file=sys.stderr)
    item = find_schedule(sdk, flow_id, schedule.id, cancelled=True)
    if item is not None:
        return item
    raise RuntimeError("Cancelled schedule missing from list")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("Pass an existing test routine ID")
    scheduled_runs(MobilerunSDK(), sys.argv[1])
