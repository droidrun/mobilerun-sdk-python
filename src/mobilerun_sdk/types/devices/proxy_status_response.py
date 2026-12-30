# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from ..._models import BaseModel

__all__ = ["ProxyStatusResponse"]


class ProxyStatusResponse(BaseModel):
    id: Optional[str] = None
    """
    Id of the attached proxy when it was attached by id (Mobilerun Connect or BYO);
    null for an inline socks5 proxy.
    """

    connected: bool

    name: Optional[str] = None
    """Active proxy name"""

    protocol: Optional[str] = None
    """Active proxy protocol (socks5)."""

    source: Optional[Literal["connect", "byo", "socks5"]] = None
    """How the attached proxy was supplied."""

    schema_: Optional[str] = FieldInfo(alias="$schema", default=None)
    """A URL to the JSON Schema for this object."""
