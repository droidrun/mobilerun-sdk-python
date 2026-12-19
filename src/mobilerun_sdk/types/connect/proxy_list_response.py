# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from datetime import datetime
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from ..._models import BaseModel

__all__ = ["ProxyListResponse", "Item", "Pagination"]


class Item(BaseModel):
    """A provisioned proxy without its credentials."""

    id: str

    country: str
    """ISO 3166-1 alpha-2 country code (lowercase)."""

    created_at: datetime = FieldInfo(alias="createdAt")

    host: str

    name: str
    """Display name for the proxy.

    Set it on create or change it with PATCH; when no name has been set, a label
    generated from the proxy's country, type, and id is returned instead — so this
    is never empty.
    """

    port: int

    status: Literal["checking", "pending_payment", "provisioning", "active", "cancelling", "ended", "error"]
    """Lifecycle of a proxy.

    A freshly created proxy is `checking` while its billing identity is being
    resolved — clients should poll until a `paymentUrl` or a later status appears —
    then `provisioning` — or `pending_payment` until the customer completes checkout
    — and becomes `active` once its upstream is assigned. `cancelling` retains full
    access through the paid period; when the subscription expires the proxy is
    `ended`. `error` marks a failed provisioning attempt.
    """

    type: Literal["dedicated_residential", "residential", "mobile"]

    username: str

    billing_mode: Optional[Literal["included", "standalone_paid"]] = FieldInfo(alias="billingMode", default=None)

    status_reason: Optional[str] = FieldInfo(alias="statusReason", default=None)
    """
    Human-readable explanation, present only while the proxy is waiting on something
    that failed and is being retried automatically — for example a `checking` proxy
    whose checkout could not be created yet. Omitted once the retry succeeds or the
    proxy moves on. Plain text meant for the customer: escape it before rendering
    (never insert it as HTML), and do not parse it.
    """


class Pagination(BaseModel):
    """Pagination metadata for a list response."""

    has_next: bool = FieldInfo(alias="hasNext")
    """Whether a next page exists."""

    has_prev: bool = FieldInfo(alias="hasPrev")
    """Whether a previous page exists."""

    page: int
    """Current page number (1-based)."""

    pages: int
    """Total number of pages."""

    page_size: int = FieldInfo(alias="pageSize")
    """Number of items per page."""

    total: int
    """Total number of items across all pages."""


class ProxyListResponse(BaseModel):
    """A page of proxies."""

    items: List[Item]

    pagination: Pagination
    """Pagination metadata for a list response."""
