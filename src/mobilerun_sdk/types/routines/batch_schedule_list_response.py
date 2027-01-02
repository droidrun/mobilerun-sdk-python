# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List

from ..._models import BaseModel
from ..shared.pagination import Pagination
from .batch_schedule_summary import BatchScheduleSummary

__all__ = ["BatchScheduleListResponse"]


class BatchScheduleListResponse(BaseModel):
    items: List[BatchScheduleSummary]

    pagination: Pagination
