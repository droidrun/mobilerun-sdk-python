# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from datetime import datetime
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from .._models import BaseModel
from .shared.pagination import Pagination

__all__ = ["RoutineFileListResponse", "Item", "ItemFile", "ItemFileAttachedTo"]


class ItemFileAttachedTo(BaseModel):
    id: str

    type: str


class ItemFile(BaseModel):
    """The stored file as files-api describes it.

    Null when there is no files-api file for this entry (an older entry without one, or a file files-api no longer returns).
    """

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

    created_at: Optional[datetime] = FieldInfo(alias="createdAt", default=None)
    """Deprecated: use file.createdAt."""

    execution_id: str = FieldInfo(alias="executionId")

    file: Optional[ItemFile] = None
    """The stored file as files-api describes it.

    Null when there is no files-api file for this entry (an older entry without one,
    or a file files-api no longer returns).
    """

    filename: str
    """Deprecated: use file.filename."""

    flow_deleted: bool = FieldInfo(alias="flowDeleted")
    """
    True when the routine no longer exists (replaced by a deploy, or deleted before
    its files were deleted with it). Its files stay until you delete them.
    """

    flow_id: str = FieldInfo(alias="flowId")

    flow_name: Optional[str] = FieldInfo(alias="flowName", default=None)
    """Null when the routine no longer exists."""

    folder: str
    """Canonical folder the file was saved under, for example "/Exports/241109"."""

    kind: Literal["recording", "screenshot", "file"]

    mime_type: str = FieldInfo(alias="mimeType")
    """Deprecated: use file.mimeType."""

    size_bytes: int = FieldInfo(alias="sizeBytes")
    """Deprecated: use file.sizeBytes."""


class RoutineFileListResponse(BaseModel):
    items: List[Item]

    pagination: Pagination
