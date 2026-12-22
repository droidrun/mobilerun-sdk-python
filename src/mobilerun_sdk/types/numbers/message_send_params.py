# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, Annotated, TypedDict

from ..._utils import PropertyInfo

__all__ = ["MessageSendParams"]


class MessageSendParams(TypedDict, total=False):
    body: Required[str]
    """SMS body text, up to 1600 characters (longer bodies are rejected with 400).

    A number's own limit may be lower and is answered 422 body_too_long.
    """

    to: Required[str]
    """
    Recipient: a phone number (E.164 or a US 10/11-digit number), or an e-mail
    address (an Apple ID, sent as iMessage) on numbers whose line is a phone that
    can address one. A phone that cannot ends the message as failed. Destinations
    the number cannot send to are rejected with 422 unsupported_destination, other
    values with 422 invalid_recipient.
    """

    delivery_report: Annotated[bool, PropertyInfo(alias="deliveryReport")]
    """Deprecated: best effort and ignored on most lines.

    Hosted SIM numbers return no carrier delivery report, so their messages end at
    `sent` and no `sms.send.delivered` event follows. Defaults to false.
    """
