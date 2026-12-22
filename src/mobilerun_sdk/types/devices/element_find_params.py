# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union
from typing_extensions import Required, Annotated, TypeAlias, TypedDict

from ..._utils import PropertyInfo

__all__ = ["ElementFindParams", "Variant0", "Variant1", "Variant2", "Variant3", "Variant4", "Variant5"]


class Variant0(TypedDict, total=False):
    text: Required[str]
    """Literal criterion; all supplied criteria are ANDed.

    Contains criteria are case-insensitive substrings.
    """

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


class Variant1(TypedDict, total=False):
    id: Required[str]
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


class Variant2(TypedDict, total=False):
    description: Required[str]
    """Literal criterion; all supplied criteria are ANDed.

    Contains criteria are case-insensitive substrings.
    """

    id: str
    """Literal criterion; all supplied criteria are ANDed.

    Contains criteria are case-insensitive substrings.
    """

    any_contains: Annotated[str, PropertyInfo(alias="anyContains")]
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


class Variant3(TypedDict, total=False):
    text_contains: Required[Annotated[str, PropertyInfo(alias="textContains")]]
    """Literal criterion; all supplied criteria are ANDed.

    Contains criteria are case-insensitive substrings.
    """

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

    wait_ms: Annotated[int, PropertyInfo(alias="waitMs")]
    """Lookup budget including state reads.

    0 means one read (at most 10 seconds); positive values wait 250 ms between
    reads. The input acknowledgement is separate.
    """

    x_device_display_id: Annotated[int, PropertyInfo(alias="X-Device-Display-ID")]


class Variant4(TypedDict, total=False):
    description_contains: Required[Annotated[str, PropertyInfo(alias="descriptionContains")]]
    """Literal criterion; all supplied criteria are ANDed.

    Contains criteria are case-insensitive substrings.
    """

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


class Variant5(TypedDict, total=False):
    any_contains: Required[Annotated[str, PropertyInfo(alias="anyContains")]]
    """Literal criterion; all supplied criteria are ANDed.

    Contains criteria are case-insensitive substrings.
    """

    id: str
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


ElementFindParams: TypeAlias = Union[Variant0, Variant1, Variant2, Variant3, Variant4, Variant5]
