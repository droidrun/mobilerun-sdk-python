# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from datetime import datetime
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from ..._models import BaseModel

__all__ = ["BatchScheduleOnceRule"]


class BatchScheduleOnceRule(BaseModel):
    id: str

    date_time: datetime = FieldInfo(alias="dateTime")

    type: Literal["once"]
