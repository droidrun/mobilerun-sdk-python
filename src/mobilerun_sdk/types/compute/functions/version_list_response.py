# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Dict, List, Union, Optional
from datetime import datetime
from typing_extensions import Literal, TypeAlias

from pydantic import Field as FieldInfo

from ...._models import BaseModel
from ...shared.pagination import Pagination

__all__ = [
    "VersionListResponse",
    "Data",
    "DataItem",
    "DataItemAPIKey",
    "DataItemAPIKeyPermissions",
    "DataItemAPIKeyFull",
    "DataItemFile",
    "DataItemFileAttachedTo",
    "DataItemInspectError",
    "DataItemInspectErrorError",
    "DataItemInspectErrorErrorRepair",
    "DataItemManifest",
    "DataItemManifestCredential",
    "DataItemRequires",
    "DataItemRequiresSlot",
    "DataItemRequiresSlotUnionMember0",
    "DataItemRequiresSlotUnionMember1",
    "DataItemRequiresSlotUnionMember2",
    "DataItemRequiresSlotUnionMember3",
]


class DataItemAPIKeyPermissions(BaseModel):
    permissions: Dict[str, List[str]]


class DataItemAPIKeyFull(BaseModel):
    full: Literal[True]


DataItemAPIKey: TypeAlias = Union[DataItemAPIKeyPermissions, DataItemAPIKeyFull]


class DataItemFileAttachedTo(BaseModel):
    id: str

    type: str


class DataItemFile(BaseModel):
    """
    The stored source of this version, as files-api describes it; null when there is none.
    """

    id: str

    attached_to: Optional[DataItemFileAttachedTo] = FieldInfo(alias="attachedTo", default=None)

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


class DataItemInspectErrorErrorRepair(BaseModel):
    action: str

    hint: str


class DataItemInspectErrorError(BaseModel):
    code: str

    message: str

    line: Optional[int] = None

    repair: Optional[DataItemInspectErrorErrorRepair] = None


class DataItemInspectError(BaseModel):
    code: str

    message: str

    errors: Optional[List[DataItemInspectErrorError]] = None


class DataItemManifestCredential(BaseModel):
    name: str

    package_name: str = FieldInfo(alias="packageName")


class DataItemManifest(BaseModel):
    credentials: Optional[List[DataItemManifestCredential]] = None

    hosts: Optional[List[str]] = None

    scopes: Optional[List[str]] = None


class DataItemRequiresSlotUnionMember0(BaseModel):
    kind: Literal["mailbox"]

    many: bool

    name: str


class DataItemRequiresSlotUnionMember1(BaseModel):
    kind: Literal["mailboxes"]

    many: Literal[False]

    name: str


class DataItemRequiresSlotUnionMember2(BaseModel):
    kind: Literal["credential"]

    many: bool

    name: str

    package: str


class DataItemRequiresSlotUnionMember3(BaseModel):
    kind: Literal["credentials"]

    many: Literal[False]

    name: str

    package: str


DataItemRequiresSlot: TypeAlias = Union[
    DataItemRequiresSlotUnionMember0,
    DataItemRequiresSlotUnionMember1,
    DataItemRequiresSlotUnionMember2,
    DataItemRequiresSlotUnionMember3,
]


class DataItemRequires(BaseModel):
    """
    What the function declares it needs; null for a version inspected by an older runtime.
    """

    credentials: List[str]
    """Package names of the vault credentials the function reads, sorted and unique."""

    device: bool
    """The function needs a device; a run without one is refused."""

    mailbox: bool
    """The function uses a mailbox."""

    proxy: bool
    """The function uses a proxy."""

    tasks: bool
    """The function starts tasks."""

    ai: Optional[bool] = None
    """The function calls the platform AI; usage is billed to the run organization."""

    mailbox_label: Optional[str] = FieldInfo(alias="mailboxLabel", default=None)
    """
    Label of the mailbox the function binds with binding(label=...); absent when it
    takes the owner's only mailbox or uses none.
    """

    slots: Optional[List[DataItemRequiresSlot]] = None


class DataItem(BaseModel):
    api_key: DataItemAPIKey = FieldInfo(alias="apiKey")

    contract_sha256: Optional[str] = FieldInfo(alias="contractSha256", default=None)
    """
    SHA-256 of the RFC 8785 contract (apiKey, datasetKey, inputSchema, manifest,
    outputKind, outputSchema, requires); null until the version is ready.
    """

    created_at: datetime = FieldInfo(alias="createdAt")

    file: Optional[DataItemFile] = None
    """
    The stored source of this version, as files-api describes it; null when there is
    none.
    """

    function_id: str = FieldInfo(alias="functionId")

    input_schema: Optional[Dict[str, object]] = FieldInfo(alias="inputSchema", default=None)

    inspect_error: Optional[DataItemInspectError] = FieldInfo(alias="inspectError", default=None)

    manifest: DataItemManifest

    manifest_sha256: str = FieldInfo(alias="manifestSha256")
    """SHA-256 of the manifest in A1 v2 canonical bytes (code-point key order, ASCII)."""

    output_kind: Optional[str] = FieldInfo(alias="outputKind", default=None)

    output_schema: Optional[Dict[str, object]] = FieldInfo(alias="outputSchema", default=None)

    requires: Optional[DataItemRequires] = None
    """
    What the function declares it needs; null for a version inspected by an older
    runtime.
    """

    runtime_version: Optional[str] = FieldInfo(alias="runtimeVersion", default=None)
    """
    The runtime this version is pinned to; null for a version created before
    pinning.
    """

    sha256: str

    size_bytes: int = FieldInfo(alias="sizeBytes")
    """Deprecated: use file.sizeBytes."""

    status: Literal["pending_inspection", "ready", "rejected"]

    version: int


class Data(BaseModel):
    items: List[DataItem]

    pagination: Pagination


class VersionListResponse(BaseModel):
    data: Data
