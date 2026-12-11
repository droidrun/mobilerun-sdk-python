# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, Required, Annotated, TypedDict

from ..._utils import PropertyInfo

__all__ = ["KeyboardWriteParams"]


class KeyboardWriteParams(TypedDict, total=False):
    text: Required[str]

    clear: bool

    completion_mode: Annotated[Literal["accepted", "committed"], PropertyInfo(alias="completionMode")]
    """Completion guarantee.

    accepted returns after the input provider accepts the operation; committed
    additionally waits for the focused UI state to contain the complete text or
    become quiescent.
    """

    error_rate: Annotated[float, PropertyInfo(alias="errorRate")]
    """
    Per-character mistake-and-correct rate for humanized typing, as a fraction from
    0 to 0.5. -1 uses the server default (0.02).
    """

    humanize: bool
    """Request human-like input where supported by the device.

    Defaults to false. Humanized typing applies to Android cloud devices for text up
    to 20 characters; longer text, emoji and text typed while the keyboard is hidden
    are entered directly.
    """

    wpm: int
    """Words per minute for humanized typing, 30–300. 0 uses the device default."""

    x_device_display_id: Annotated[int, PropertyInfo(alias="X-Device-Display-ID")]
