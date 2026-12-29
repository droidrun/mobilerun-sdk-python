# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional

from pydantic import Field as FieldInfo

from ..._models import BaseModel

__all__ = ["IdleTimeoutRetrieveResponse"]


class IdleTimeoutRetrieveResponse(BaseModel):
    default_minutes: int = FieldInfo(alias="defaultMinutes")
    """
    The platform default idle timeout in minutes that applies while the workspace
    has no setting; 0 = no default.
    """

    minutes: Optional[int] = None
    """
    The workspace's own idle timeout in minutes: 0 = auto-stop off, 5 to 240 =
    custom, null = not set (the platform default applies).
    """

    schema_: Optional[str] = FieldInfo(alias="$schema", default=None)
    """A URL to the JSON Schema for this object."""
