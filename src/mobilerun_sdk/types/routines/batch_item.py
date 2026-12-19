# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Dict, Optional
from datetime import datetime
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from ..._models import BaseModel

__all__ = ["BatchItem"]


class BatchItem(BaseModel):
    attempt: int

    device_id: Optional[str] = FieldInfo(alias="deviceId", default=None)

    error: Optional[str] = None

    execution_id: Optional[str] = FieldInfo(alias="executionId", default=None)

    finished_at: Optional[datetime] = FieldInfo(alias="finishedAt", default=None)

    generation: int

    index: int

    payload: Dict[str, object]

    started_at: Optional[datetime] = FieldInfo(alias="startedAt", default=None)

    status: Literal["pending", "active", "succeeded", "failed", "cancelled"]
