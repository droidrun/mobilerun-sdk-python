# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional
from datetime import datetime
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from ..._models import BaseModel

__all__ = ["BatchScheduleOccurrence"]


class BatchScheduleOccurrence(BaseModel):
    id: str

    batch_id: Optional[str] = FieldInfo(alias="batchId", default=None)

    created_at: datetime = FieldInfo(alias="createdAt")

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

    schedule_id: str = FieldInfo(alias="scheduleId")

    status: Literal["planned", "paused", "skipped", "started", "missed", "failed"]

    updated_at: datetime = FieldInfo(alias="updatedAt")
