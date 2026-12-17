# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from datetime import datetime

from pydantic import Field as FieldInfo

from ..._models import BaseModel

__all__ = ["ExecutionGetMetricsResponse", "Data", "DataByStatus", "DataSeries", "DataSeriesByStatus"]


class DataByStatus(BaseModel):
    cancelled: int

    failed: int

    invalid: int

    pending: int

    running: int

    skipped: int

    success: int


class DataSeriesByStatus(BaseModel):
    cancelled: int

    failed: int

    invalid: int

    pending: int

    running: int

    skipped: int

    success: int


class DataSeries(BaseModel):
    by_status: DataSeriesByStatus = FieldInfo(alias="byStatus")

    date: str

    success_rate: Optional[float] = FieldInfo(alias="successRate", default=None)
    """
    Percentage 0–100 of finished live runs that succeeded: success ÷ (success +
    failed + invalid). Skipped, cancelled, pending and running runs are not counted.
    Null when no run finished. Counts every run, so a retried batch item counts each
    attempt.
    """

    total: int


class Data(BaseModel):
    avg_duration_ms: Optional[float] = FieldInfo(alias="avgDurationMs", default=None)

    by_status: DataByStatus = FieldInfo(alias="byStatus")

    last_execution_at: Optional[datetime] = FieldInfo(alias="lastExecutionAt", default=None)

    success_rate: Optional[float] = FieldInfo(alias="successRate", default=None)
    """
    Percentage 0–100 of finished live runs that succeeded: success ÷ (success +
    failed + invalid). Skipped, cancelled, pending and running runs are not counted.
    Null when no run finished. Counts every run, so a retried batch item counts each
    attempt.
    """

    total: int

    series: Optional[List[DataSeries]] = None
    """Present only when `interval` is set.

    One point per calendar day from `from` to `to` in `timezone`, oldest first, days
    without runs included with zeros. Same live-run filter and success-rate rule as
    the totals.
    """


class ExecutionGetMetricsResponse(BaseModel):
    data: Data
