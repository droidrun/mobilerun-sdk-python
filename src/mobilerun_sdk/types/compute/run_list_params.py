# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, Annotated, TypedDict

from ..._utils import PropertyInfo

__all__ = ["RunListParams"]


class RunListParams(TypedDict, total=False):
    function_id: Annotated[str, PropertyInfo(alias="functionId")]

    page: int

    page_size: Annotated[int, PropertyInfo(alias="pageSize")]

    status: Literal["running", "done", "failed", "cancelled"]
    """
    Cancellation is terminal only once confirmed; a cancellation request alone
    remains running.
    """
