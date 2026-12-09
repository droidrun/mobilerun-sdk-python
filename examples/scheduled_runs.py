# Schedule then cancel without dispatching a device run. Pass an existing test routine ID.
import sys
from datetime import datetime, timezone, timedelta

from mobilerun_sdk import MobilerunSDK
from mobilerun_sdk.types.routines.scheduled_run_list_response import Item


def scheduled_runs(sdk: MobilerunSDK, flow_id: str) -> Item:
    runs = sdk.api.routines.scheduled_runs
    schedule = runs.create(flow_id, run_at=datetime.now(timezone.utc) + timedelta(minutes=10), payload={}).data
    failed = False
    try:
        if not any(item.id == schedule.id for item in runs.list(flow_id).items):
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
    for item in runs.list(flow_id, status="all").items:
        if item.id == schedule.id and item.status == "cancelled":
            return item
    raise RuntimeError("Cancelled schedule missing from list")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("Pass an existing test routine ID")
    scheduled_runs(MobilerunSDK(), sys.argv[1])
