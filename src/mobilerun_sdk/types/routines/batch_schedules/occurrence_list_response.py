# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List

from ...._models import BaseModel
from ...shared.pagination import Pagination
from ..batch_schedule_occurrence import BatchScheduleOccurrence

__all__ = ["OccurrenceListResponse"]


class OccurrenceListResponse(BaseModel):
    items: List[BatchScheduleOccurrence]

    pagination: Pagination
