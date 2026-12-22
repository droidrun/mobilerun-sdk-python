# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from ...._models import BaseModel
from ..batch_schedule_occurrence import BatchScheduleOccurrence

__all__ = ["OccurrenceUpdateResponse"]


class OccurrenceUpdateResponse(BaseModel):
    data: BatchScheduleOccurrence
