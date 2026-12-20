# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from .._models import BaseModel

__all__ = ["RoutineRunResponse", "Data", "DataSkipped"]


class DataSkipped(BaseModel):
    """
    Why no execution was admitted: device_required means no device and actions are not device-free eligible; flow_disabled means disabled at admission; flow_unavailable means missing or archived at admission; device_unavailable means the requested phone is unavailable for the routine (see deviceHealth on the routine). Blocked flows keep their existing error response. Manual runs ignore trigger conditions.
    """

    reason: Literal["device_required", "flow_disabled", "flow_unavailable", "device_unavailable"]


class Data(BaseModel):
    enqueued_count: int = FieldInfo(alias="enqueuedCount")

    execution_ids: List[str] = FieldInfo(alias="executionIds")
    """Ids of the executions this run created.

    An idempotent replay returns the ids of the original run.
    """

    skipped: Optional[DataSkipped] = None
    """
    Why no execution was admitted: device_required means no device and actions are
    not device-free eligible; flow_disabled means disabled at admission;
    flow_unavailable means missing or archived at admission; device_unavailable
    means the requested phone is unavailable for the routine (see deviceHealth on
    the routine). Blocked flows keep their existing error response. Manual runs
    ignore trigger conditions.
    """


class RoutineRunResponse(BaseModel):
    data: Data
