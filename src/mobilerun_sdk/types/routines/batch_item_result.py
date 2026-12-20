# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Dict, List, Optional
from datetime import datetime
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from ..._models import BaseModel

__all__ = ["BatchItemResult", "File", "FileFile", "FileFileAttachedTo"]


class FileFileAttachedTo(BaseModel):
    id: str

    type: str


class FileFile(BaseModel):
    """The stored file as files-api describes it.

    Null when there is no files-api file for this entry (an older entry without one, or a file files-api no longer returns).
    """

    id: str

    attached_to: Optional[FileFileAttachedTo] = FieldInfo(alias="attachedTo", default=None)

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


class File(BaseModel):
    file: Optional[FileFile] = None
    """The stored file as files-api describes it.

    Null when there is no files-api file for this entry (an older entry without one,
    or a file files-api no longer returns).
    """

    file_id: str = FieldInfo(alias="fileId")

    filename: str
    """Deprecated: use file.filename."""

    mime_type: str = FieldInfo(alias="mimeType")
    """Deprecated: use file.mimeType."""

    size_bytes: int = FieldInfo(alias="sizeBytes")
    """Deprecated: use file.sizeBytes."""


class BatchItemResult(BaseModel):
    execution_status: Literal["pending", "running", "success", "failed", "cancelled", "skipped", "invalid"] = FieldInfo(
        alias="executionStatus"
    )

    files: List[File]

    steps: List[Dict[str, object]]
    """
    Current attempt steps, including nested loop iterations, as in execution detail.
    """

    truncated: bool
    """True when the item result exceeded 1 MiB and step bodies were replaced."""
