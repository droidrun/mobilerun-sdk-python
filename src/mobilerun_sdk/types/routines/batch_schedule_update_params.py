# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, Union, Iterable, Optional
from datetime import datetime
from typing_extensions import Literal, Required, Annotated, TypeAlias, TypedDict

from ..._types import SequenceNotStr
from ..._utils import PropertyInfo

__all__ = [
    "BatchScheduleUpdateParams",
    "BatchTemplate",
    "BatchTemplateItem",
    "Rule",
    "RuleUnionMember0",
    "RuleUnionMember1",
    "RuleUnionMember2",
]


class BatchScheduleUpdateParams(TypedDict, total=False):
    flow_id: Required[Annotated[str, PropertyInfo(alias="flowId")]]

    batch_template: Annotated[BatchTemplate, PropertyInfo(alias="batchTemplate")]

    name: str

    rules: Iterable[Rule]

    starting_deadline_seconds: Annotated[int, PropertyInfo(alias="startingDeadlineSeconds")]

    suspend: bool

    time_zone: Annotated[str, PropertyInfo(alias="timeZone")]


class BatchTemplateItem(TypedDict, total=False):
    payload: Dict[str, object]
    """For schedule flows, payload fields override stored inputs for this run only.

    Other stored fields are kept.
    """


class BatchTemplate(TypedDict, total=False):
    items: Required[Iterable[BatchTemplateItem]]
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


class RuleUnionMember0(TypedDict, total=False):
    date_time: Required[Annotated[Union[str, datetime], PropertyInfo(alias="dateTime", format="iso8601")]]

    type: Required[Literal["once"]]


class RuleUnionMember1(TypedDict, total=False):
    expression: Required[str]

    type: Required[Literal["cron"]]


class RuleUnionMember2(TypedDict, total=False):
    rrule: Required[str]

    type: Required[Literal["recurring"]]


Rule: TypeAlias = Union[RuleUnionMember0, RuleUnionMember1, RuleUnionMember2]
