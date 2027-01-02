# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Union, Optional
from datetime import datetime
from typing_extensions import Literal, TypeAlias

from pydantic import Field as FieldInfo

from ..._models import BaseModel

__all__ = [
    "FileConfirmResponse",
    "File",
    "FileAttachedTo",
    "CollectionStatus",
    "CollectionStatusUnionMember0",
    "CollectionStatusUnionMember0Records",
    "CollectionStatusUnionMember1",
]


class FileAttachedTo(BaseModel):
    id: str

    type: str


class File(BaseModel):
    id: str

    attached_to: Optional[FileAttachedTo] = FieldInfo(alias="attachedTo", default=None)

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


class CollectionStatusUnionMember0Records(BaseModel):
    reported: int

    unit: str


class CollectionStatusUnionMember0(BaseModel):
    completeness: Literal["complete", "partial", "none", "unknown"]

    coverage: Literal["exhaustive", "bounded", "unknown"]

    end_reached: bool = FieldInfo(alias="endReached")

    records: CollectionStatusUnionMember0Records

    resumable: bool

    version: Literal[1]


class CollectionStatusUnionMember1(BaseModel):
    completeness: Literal["unknown"]

    coverage: Literal["unknown"]

    end_reached: Literal[False] = FieldInfo(alias="endReached")

    resumable: Literal[False]

    version: Literal[1]


CollectionStatus: TypeAlias = Union[CollectionStatusUnionMember0, CollectionStatusUnionMember1]


class FileConfirmResponse(BaseModel):
    actual_size_bytes: float = FieldInfo(alias="actualSizeBytes")
    """Deprecated: use file.sizeBytes."""

    created_at: datetime = FieldInfo(alias="createdAt")
    """Deprecated: use file.createdAt."""

    created_by: Literal["user", "agent", "workflow"] = FieldInfo(alias="createdBy")

    display_name: Optional[str] = FieldInfo(alias="displayName", default=None)

    enabled: bool

    file: Optional[File] = None

    file_id: str = FieldInfo(alias="fileId")

    filename: str
    """Deprecated: use file.filename."""

    mime_type: str = FieldInfo(alias="mimeType")
    """Deprecated: use file.mimeType."""

    size_bytes: float = FieldInfo(alias="sizeBytes")
    """Deprecated: use file.sizeBytes."""

    state: Literal["ready"]

    vision_eligible: bool = FieldInfo(alias="visionEligible")
    """
    True when the agent receives this file as an image (supported image type within
    the size limit). Not a promise that it is attached to the next turn (per-turn
    limit).
    """

    zone: Literal["user", "agent", "workflow", "skills"]

    agent_id: Optional[str] = FieldInfo(alias="agentId", default=None)

    collection_status: Optional[CollectionStatus] = FieldInfo(alias="collectionStatus", default=None)
