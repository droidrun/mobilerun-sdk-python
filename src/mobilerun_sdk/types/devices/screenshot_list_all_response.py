# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from datetime import datetime
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from ..._models import BaseModel

__all__ = ["ScreenshotListAllResponse", "Item", "ItemFile", "ItemFileAttachedTo"]


class ItemFileAttachedTo(BaseModel):
    id: str

    type: str


class ItemFile(BaseModel):
    id: str

    attached_to: Optional[ItemFileAttachedTo] = FieldInfo(alias="attachedTo", default=None)

    billed: bool

    created_at: datetime = FieldInfo(alias="createdAt")

    created_by: Optional[str] = FieldInfo(alias="createdBy", default=None)

    deletable: bool
    """Whether the owner may delete this File through DELETE /files/{id}"""

    deleted_at: Optional[datetime] = FieldInfo(alias="deletedAt", default=None)

    delete_reason: Optional[Literal["expired", "user", "resource", "abandoned"]] = FieldInfo(
        alias="deleteReason", default=None
    )

    expires_at: Optional[datetime] = FieldInfo(alias="expiresAt", default=None)

    filename: str

    md5: Optional[str] = None

    mime_type: str = FieldInfo(alias="mimeType")

    purpose: str
    """Purpose name, see the purposes list."""

    sha256: Optional[str] = None

    size_bytes: float = FieldInfo(alias="sizeBytes")

    source: Literal["user", "agent", "workflow", "system"]

    status: Literal["pending", "ready", "deleting", "deleted"]

    url: str


class Item(BaseModel):
    id: str

    captured_at: datetime = FieldInfo(alias="capturedAt")

    device_id: str = FieldInfo(alias="deviceId")

    expires_at: datetime = FieldInfo(alias="expiresAt")
    """Deprecated: file.expiresAt."""

    file: Optional[ItemFile] = None

    recording_id: Optional[str] = FieldInfo(alias="recordingId", default=None)

    size_bytes: int = FieldInfo(alias="sizeBytes")
    """Deprecated: file.sizeBytes."""

    file_id: Optional[str] = FieldInfo(alias="fileId", default=None)
    """Deprecated: use file.id."""


class ScreenshotListAllResponse(BaseModel):
    items: Optional[List[Item]] = None

    next_cursor: str = FieldInfo(alias="nextCursor")

    schema_: Optional[str] = FieldInfo(alias="$schema", default=None)
    """A URL to the JSON Schema for this object."""
