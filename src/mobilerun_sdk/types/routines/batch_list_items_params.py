# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, Required, Annotated, TypedDict

from ..._utils import PropertyInfo

__all__ = ["BatchListItemsParams"]


class BatchListItemsParams(TypedDict, total=False):
    flow_id: Required[Annotated[str, PropertyInfo(alias="flowId")]]

    include: Literal["result"]
    """
    Add the finished current attempt’s steps and files as `result`; null for
    unfinished items.
    """

    page: int

    page_size: Annotated[int, PropertyInfo(alias="pageSize")]

    status: Literal["pending", "active", "succeeded", "failed", "cancelled"]
