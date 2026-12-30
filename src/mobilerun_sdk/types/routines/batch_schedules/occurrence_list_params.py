# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, Required, Annotated, TypedDict

from ...._utils import PropertyInfo

__all__ = ["OccurrenceListParams"]


class OccurrenceListParams(TypedDict, total=False):
    flow_id: Required[Annotated[str, PropertyInfo(alias="flowId")]]

    page: int

    page_size: Annotated[int, PropertyInfo(alias="pageSize")]

    status: Literal["upcoming", "all"]
