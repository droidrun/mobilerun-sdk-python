# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union
from datetime import datetime
from typing_extensions import Literal, Annotated, TypedDict

from ..._utils import PropertyInfo

__all__ = ["ExecutionGetMetricsParams"]


class ExecutionGetMetricsParams(TypedDict, total=False):
    flow_id: Annotated[str, PropertyInfo(alias="flowId")]

    from_: Annotated[Union[str, datetime, None], PropertyInfo(alias="from", format="iso8601")]

    interval: Literal["day"]
    """Add a daily series.

    Requires `timezone`, `from` and `to`, with `from` before `to` and at most 92
    calendar days, `to` inclusive. Omit for totals only.
    """

    timezone: str
    """IANA time zone for calendar-day buckets, for example Europe/Berlin.

    Required when `interval` is set; cannot be used without `interval`.
    """

    to: Annotated[Union[str, datetime, None], PropertyInfo(format="iso8601")]

    trigger_id: Annotated[str, PropertyInfo(alias="triggerId")]
