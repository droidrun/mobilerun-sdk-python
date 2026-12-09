# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, Union, Iterable, Optional
from datetime import datetime
from typing_extensions import Required, Annotated, TypedDict

from ..._types import SequenceNotStr
from ..._utils import PropertyInfo

__all__ = ["BatchCreateParams", "Item"]


class BatchCreateParams(TypedDict, total=False):
    items: Required[Iterable[Item]]
    """The work items.

    Item `index` is the position in this list; each payload is validated like the
    payload of Run now.
    """

    active_deadline_seconds: Annotated[Optional[int], PropertyInfo(alias="activeDeadlineSeconds")]
    """Running time after which the batch fails.

    The clock starts at the first start and restarts on resume. Unlimited when
    omitted or null.
    """

    backoff_limit_per_item: Annotated[int, PropertyInfo(alias="backoffLimitPerItem")]
    """Retries per failed item. Defaults to 0."""

    device_ids: Annotated[SequenceNotStr[str], PropertyInfo(alias="deviceIds")]
    """The phone pool. Defaults to the devices bound to the flow."""

    max_failed_items: Annotated[Optional[int], PropertyInfo(alias="maxFailedItems")]
    """
    The batch fails once more items than this have failed (0 stops at the first
    failed item). Unlimited when omitted or null.
    """

    parallelism: int
    """Items running at once, 1 to the pool size. Defaults to the pool size."""

    start_at: Annotated[Union[str, datetime], PropertyInfo(alias="startAt", format="iso8601")]
    """RFC 3339 time with an offset, at most 30 days ahead.

    A time in the past starts the batch now.
    """

    suspend: bool
    """Create the batch suspended; resume it with PATCH."""


class Item(TypedDict, total=False):
    payload: Dict[str, object]
    """For schedule flows, payload fields override stored inputs for this run only.

    Other stored fields are kept.
    """
