# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, Annotated, TypedDict

from ..._utils import PropertyInfo

__all__ = ["FunctionListParams"]


class FunctionListParams(TypedDict, total=False):
    category: str

    function_id: Annotated[str, PropertyInfo(alias="functionId")]
    """Return only the listing of this function."""

    installed: Literal["true", "false"]
    """Only listings the caller's organisation has installed (true)."""

    page: int

    page_size: Annotated[int, PropertyInfo(alias="pageSize")]

    search: str
    """Case-insensitive substring of title or summary."""
