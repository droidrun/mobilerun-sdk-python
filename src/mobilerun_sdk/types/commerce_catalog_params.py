# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, TypedDict

__all__ = ["CommerceCatalogParams"]


class CommerceCatalogParams(TypedDict, total=False):
    category: Literal["plan", "device", "proxy", "number", "mailbox", "top_up"]
