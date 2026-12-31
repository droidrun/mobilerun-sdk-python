# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional
from typing_extensions import Literal

from ..._models import BaseModel

__all__ = ["MessageDeletion"]


class MessageDeletion(BaseModel):
    """Progress of a requested delete; `null` when no delete was requested."""

    state: Literal["pending", "deleted", "refused"]
    """
    `pending` while the message is being removed from the phone, `deleted` once it
    is gone (a deleted message is no longer returned), `refused` when it could not
    be removed (the message stays; call delete again to retry).
    """

    reason: Optional[
        Literal[
            "ambiguous",
            "not_on_screen",
            "ui_changed",
            "unsupported_message",
            "not_deleted",
            "device_unsupported",
            "device_not_found",
            "device_unavailable",
        ]
    ] = None
    """Why the delete was refused. Set only when `state` is `refused`."""
