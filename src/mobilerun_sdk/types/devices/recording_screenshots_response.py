# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from datetime import datetime
from typing_extensions import Literal, TypeAlias

from pydantic import Field as FieldInfo

from ..._models import BaseModel

__all__ = [
    "RecordingScreenshotsResponse",
    "RecordingScreenshotsResponseItem",
    "RecordingScreenshotsResponseItemFile",
    "RecordingScreenshotsResponseItemFileAttachedTo",
]


class RecordingScreenshotsResponseItemFileAttachedTo(BaseModel):
    id: str

    type: str


class RecordingScreenshotsResponseItemFile(BaseModel):
    id: str

    attached_to: Optional[RecordingScreenshotsResponseItemFileAttachedTo] = FieldInfo(alias="attachedTo", default=None)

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


class RecordingScreenshotsResponseItem(BaseModel):
    id: str

    captured_at: datetime = FieldInfo(alias="capturedAt")

    file: Optional[RecordingScreenshotsResponseItemFile] = None

    size_bytes: int = FieldInfo(alias="sizeBytes")
    """Deprecated: file.sizeBytes."""

    url: str
    """Deprecated: presigned URL, valid for 15 minutes."""

    file_id: Optional[str] = FieldInfo(alias="fileId", default=None)
    """Deprecated: use file.id."""


RecordingScreenshotsResponse: TypeAlias = List[RecordingScreenshotsResponseItem]
