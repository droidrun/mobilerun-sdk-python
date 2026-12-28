# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Union, Optional
from datetime import datetime
from typing_extensions import Literal, Annotated, TypeAlias

from pydantic import Field as FieldInfo

from ..._utils import PropertyInfo
from ..._models import BaseModel
from .batch_schedule_cron_rule import BatchScheduleCronRule
from .batch_schedule_once_rule import BatchScheduleOnceRule
from .batch_schedule_recurring_rule import BatchScheduleRecurringRule

__all__ = ["BatchScheduleSummary", "LastOutcome", "Rule"]


class LastOutcome(BaseModel):
    batch_id: Optional[str] = FieldInfo(alias="batchId", default=None)

    reason: Optional[
        Literal[
            "starting_deadline_exceeded",
            "items_invalid",
            "batch_pool_empty",
            "flow_has_no_steps",
            "device_unavailable",
            "flow_blocked",
            "flow_disabled",
        ]
    ] = None

    scheduled_for: datetime = FieldInfo(alias="scheduledFor")

    status: Literal["started", "skipped", "failed", "missed"]


Rule: TypeAlias = Annotated[
    Union[BatchScheduleOnceRule, BatchScheduleCronRule, BatchScheduleRecurringRule], PropertyInfo(discriminator="type")
]


class BatchScheduleSummary(BaseModel):
    id: str

    active_batch_ids: List[str] = FieldInfo(alias="activeBatchIds")

    created_at: datetime = FieldInfo(alias="createdAt")

    flow_id: str = FieldInfo(alias="flowId")

    item_count: int = FieldInfo(alias="itemCount")

    last_outcome: Optional[LastOutcome] = FieldInfo(alias="lastOutcome", default=None)

    name: str

    next_fire_at: Optional[datetime] = FieldInfo(alias="nextFireAt", default=None)

    rules: List[Rule]

    starting_deadline_seconds: int = FieldInfo(alias="startingDeadlineSeconds")

    suspend: bool

    time_zone: str = FieldInfo(alias="timeZone")

    updated_at: datetime = FieldInfo(alias="updatedAt")
