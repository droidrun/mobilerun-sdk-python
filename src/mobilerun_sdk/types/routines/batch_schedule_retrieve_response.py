# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from ..._models import BaseModel
from .batch_schedule import BatchSchedule

__all__ = ["BatchScheduleRetrieveResponse"]


class BatchScheduleRetrieveResponse(BaseModel):
    data: BatchSchedule
