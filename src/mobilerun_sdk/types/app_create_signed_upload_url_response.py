# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Dict, List, Optional
from datetime import datetime
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from .._models import BaseModel

__all__ = [
    "AppCreateSignedUploadURLResponse",
    "R2UploadURL",
    "Upload",
    "UploadFile",
    "UploadFileAttachedTo",
    "UploadUpload",
]


class R2UploadURL(BaseModel):
    file_name: str = FieldInfo(alias="fileName")

    r2_upload_url: str = FieldInfo(alias="r2UploadUrl")


class UploadFileAttachedTo(BaseModel):
    id: str

    type: str


class UploadFile(BaseModel):
    id: str

    artifact_kind: Optional[Literal["output", "screenshot", "recording", "log"]] = FieldInfo(
        alias="artifactKind", default=None
    )
    """
    What the File is when attached to a run as an artifact; null when it may not be
    one. Derived from `purpose`.
    """

    attached_to: Optional[UploadFileAttachedTo] = FieldInfo(alias="attachedTo", default=None)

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


class UploadUpload(BaseModel):
    expires_at: datetime = FieldInfo(alias="expiresAt")

    headers: Dict[str, str]

    method: Literal["PUT"]

    url: str


class Upload(BaseModel):
    file: UploadFile

    upload: Optional[UploadUpload] = None


class AppCreateSignedUploadURLResponse(BaseModel):
    app_id: str = FieldInfo(alias="appId")
    """App ID"""

    version_id: str = FieldInfo(alias="versionId")
    """App version ID"""

    r2_upload_urls: Optional[List[R2UploadURL]] = FieldInfo(alias="r2UploadUrls", default=None)

    uploads: Optional[List[Upload]] = None
