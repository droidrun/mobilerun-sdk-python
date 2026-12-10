# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from datetime import datetime
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from ..._models import BaseModel
from .batch_counts import BatchCounts
from .batch_condition import BatchCondition

__all__ = ["Batch"]


class Batch(BaseModel):
    id: str

    active_deadline_seconds: Optional[int] = FieldInfo(alias="activeDeadlineSeconds", default=None)

    allowed_actions: List[Literal["suspend", "resume", "cancel"]] = FieldInfo(alias="allowedActions")
    """Control actions the batch accepts now. Empty once the batch has finished."""

    backoff_limit_per_item: int = FieldInfo(alias="backoffLimitPerItem")

    completed_count: int = FieldInfo(alias="completedCount")
    """Items that reached a final state: succeeded + failed + cancelled."""

    conditions: List[BatchCondition]

    counts: BatchCounts

    created_at: datetime = FieldInfo(alias="createdAt")

    device_ids: List[str] = FieldInfo(alias="deviceIds")

    excluded_device_ids: List[str] = FieldInfo(alias="excludedDeviceIds")
    """Pool phones taken out of the batch after repeated phone-level failures."""

    finished_at: Optional[datetime] = FieldInfo(alias="finishedAt", default=None)

    flow_id: str = FieldInfo(alias="flowId")

    max_failed_items: Optional[int] = FieldInfo(alias="maxFailedItems", default=None)

    parallelism: int

    start_at: Optional[datetime] = FieldInfo(alias="startAt", default=None)

    started_at: Optional[datetime] = FieldInfo(alias="startedAt", default=None)

    status: Literal["pending", "running", "suspended", "succeeded", "failed", "cancelled"]
