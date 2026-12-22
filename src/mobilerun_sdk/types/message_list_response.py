# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from datetime import datetime
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from .._models import BaseModel
from .shared.pagination import Pagination
from .numbers.message_deletion import MessageDeletion

__all__ = ["MessageListResponse", "Item", "ItemClassification"]


class ItemClassification(BaseModel):
    spam: bool


class Item(BaseModel):
    id: str

    associated_message_id: Optional[str] = FieldInfo(alias="associatedMessageId", default=None)
    """
    The message a reaction targets; null when it is not a reaction or that message
    is not stored.
    """

    body: Optional[str] = None

    channel: Optional[Literal["sms", "rcs", "imessage"]] = None
    """
    Channel the message came over, as reported by the phone or line; null when
    unknown.
    """

    classification: Optional[ItemClassification] = None

    created_at: datetime = FieldInfo(alias="createdAt")

    deletion: Optional[MessageDeletion] = None
    """Progress of a requested delete; `null` when no delete was requested."""

    delivery_status: Optional[str] = FieldInfo(alias="deliveryStatus", default=None)

    detected_sender: Optional[str] = FieldInfo(alias="detectedSender", default=None)

    direction: Literal["inbound", "outbound"]

    edited_at: Optional[datetime] = FieldInfo(alias="editedAt", default=None)
    """When the message was last edited on the phone; null when never edited."""

    esim_id: Optional[str] = FieldInfo(alias="esimId", default=None)

    has_attachments: Optional[bool] = FieldInfo(alias="hasAttachments", default=None)
    """Whether the phone reports attachments on the message; null when unknown."""

    kind: Literal["message", "reaction"]
    """message, or reaction (tapback, emoji) to the message in associatedMessageId."""

    occurred_at: datetime = FieldInfo(alias="occurredAt")

    peer_key: Optional[str] = FieldInfo(alias="peerKey", default=None)

    peer_number: Optional[str] = FieldInfo(alias="peerNumber", default=None)
    """The other party: sender for inbound, recipient for outbound.

    A phone number, a sender ID (short code or name), or an e-mail address
    (iMessage). null when unknown.
    """

    provider_code: Optional[str] = FieldInfo(alias="providerCode", default=None)

    reply_to_message_id: Optional[str] = FieldInfo(alias="replyToMessageId", default=None)
    """
    The message this one replies to; null when it is not a reply or that message is
    not stored.
    """

    retracted_at: Optional[datetime] = FieldInfo(alias="retractedAt", default=None)
    """When the message was retracted on the phone; null when not retracted.

    The body stays.
    """

    status: Literal["received", "queued", "claimed", "sending", "sent", "sent_unconfirmed", "delivered", "failed"]
    """Message status.

    Outbound messages move queued → sending → sent, or end at failed. `sent` means
    the mobile network accepted the message and is the final success status.
    `delivered` and `sent_unconfirmed` are kept for compatibility; current lines
    return no carrier delivery report, so neither is emitted.
    """

    thread_ref: Optional[str] = FieldInfo(alias="threadRef", default=None)
    """
    The phone's own conversation id; only meaningful for messages of the same phone
    line.
    """


class MessageListResponse(BaseModel):
    items: List[Item]

    pagination: Pagination
