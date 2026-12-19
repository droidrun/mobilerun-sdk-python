# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List, Union
from datetime import datetime
from typing_extensions import Literal, Annotated, TypedDict

from ..._types import SequenceNotStr
from ..._utils import PropertyInfo

__all__ = ["ExecutionListParams"]


class ExecutionListParams(TypedDict, total=False):
    agent_id: Annotated[SequenceNotStr[str], PropertyInfo(alias="agentId")]
    """Only include executions of flows currently assigned to these agents.

    Comma-separated, at most 100.
    """

    batch_id: Annotated[str, PropertyInfo(alias="batchId")]
    """Only include executions of this flow batch."""

    flow_id: Annotated[SequenceNotStr[str], PropertyInfo(alias="flowId")]
    """Only include executions of these flows. Comma-separated, at most 100."""

    from_: Annotated[Union[str, datetime, None], PropertyInfo(alias="from", format="iso8601")]

    invocation_id: Annotated[str, PropertyInfo(alias="invocationId")]

    kind: List[Literal["live", "dry_run", "verification"]]
    """Only include these execution kinds.

    Omit to include all kinds. Comma-separated, at most 100.
    """

    order_by: Annotated[Literal["startedAt", "finishedAt", "status"], PropertyInfo(alias="orderBy")]

    order_by_direction: Annotated[Literal["asc", "desc"], PropertyInfo(alias="orderByDirection")]

    page: int
    """Page number, starting at 1. Not allowed with `perFlow`."""

    page_size: Annotated[int, PropertyInfo(alias="pageSize")]
    """Items per page. Not allowed with `perFlow`."""

    per_flow: Annotated[int, PropertyInfo(alias="perFlow")]
    """
    Return the newest `perFlow` executions of each flow in `flowId` (1 to 50) in one
    read, flows in request order, newest first within a flow, without pagination.
    Requires `flowId`; only `flowId`, `kind` and `status` may be combined with it. A
    sparse `kind` or `status` filter may scan a flow's history.
    """

    search: str

    status: List[Literal["pending", "running", "success", "failed", "cancelled", "skipped", "invalid"]]
    """Only include these execution statuses.

    Omit to include all statuses. Comma-separated, at most 100.
    """

    to: Annotated[Union[str, datetime, None], PropertyInfo(format="iso8601")]

    trigger_id: Annotated[str, PropertyInfo(alias="triggerId")]
