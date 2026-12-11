# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import Required, TypedDict

__all__ = ["IdleTimeoutUpdateParams"]


class IdleTimeoutUpdateParams(TypedDict, total=False):
    minutes: Required[Optional[int]]
    """
    Minutes without client activity after which pay-as-you-go devices of the
    workspace without their own idle setting are stopped automatically: 5 to 240
    sets a custom timeout, 0 turns auto-stop off for them, null removes the
    workspace setting so the platform default applies again (if any). 1 to 4 are
    rejected.
    """
