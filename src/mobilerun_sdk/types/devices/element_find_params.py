# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Annotated, TypedDict

from ..._utils import PropertyInfo

__all__ = ["ElementFindParams"]


class ElementFindParams(TypedDict, total=False):
    id: str
    """Literal criterion; all supplied criteria are ANDed.

    Contains criteria are case-insensitive substrings.
    """

    any_contains: Annotated[str, PropertyInfo(alias="anyContains")]
    """Literal criterion; all supplied criteria are ANDed.

    Contains criteria are case-insensitive substrings.
    """

    description: str
    """Literal criterion; all supplied criteria are ANDed.

    Contains criteria are case-insensitive substrings.
    """

    description_contains: Annotated[str, PropertyInfo(alias="descriptionContains")]
    """Literal criterion; all supplied criteria are ANDed.

    Contains criteria are case-insensitive substrings.
    """

    index: int
    """
    Zero-based pre-order index among matches, after onScreen filtering where
    applicable.
    """

    limit: int

    on_screen: Annotated[bool, PropertyInfo(alias="onScreen")]
    """Filter to valid bounds intersecting the screen and enclosing scroll containers.

    Does not prove visibility or enabled state.
    """

    text: str
    """Literal criterion; all supplied criteria are ANDed.

    Contains criteria are case-insensitive substrings.
    """

    text_contains: Annotated[str, PropertyInfo(alias="textContains")]
    """Literal criterion; all supplied criteria are ANDed.

    Contains criteria are case-insensitive substrings.
    """

    wait_ms: Annotated[int, PropertyInfo(alias="waitMs")]
    """Lookup budget including state reads.

    0 means one read (at most 10 seconds); positive values wait 250 ms between
    reads. The input acknowledgement is separate.
    """

    x_device_display_id: Annotated[int, PropertyInfo(alias="X-Device-Display-ID")]
