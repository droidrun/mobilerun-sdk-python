# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Dict, List, Union, Optional
from datetime import datetime
from typing_extensions import Literal, TypeAlias

from pydantic import Field as FieldInfo

from ...._models import BaseModel

__all__ = [
    "VersionRetrieveResponse",
    "Data",
    "DataAPIKey",
    "DataAPIKeyPermissions",
    "DataAPIKeyFull",
    "DataFile",
    "DataFileAttachedTo",
    "DataInspectError",
    "DataInspectErrorError",
    "DataInspectErrorErrorRepair",
    "DataManifest",
    "DataManifestCredential",
    "DataRequires",
    "DataRequiresSlot",
    "DataRequiresSlotUnionMember0",
    "DataRequiresSlotUnionMember1",
    "DataRequiresSlotUnionMember2",
    "DataRequiresSlotUnionMember3",
]


class DataAPIKeyPermissions(BaseModel):
    permissions: Dict[str, List[str]]


class DataAPIKeyFull(BaseModel):
    full: Literal[True]


DataAPIKey: TypeAlias = Union[DataAPIKeyPermissions, DataAPIKeyFull]


class DataFileAttachedTo(BaseModel):
    id: str

    type: str


class DataFile(BaseModel):
    """
    The stored source of this version, as files-api describes it; null when there is none.
    """

    id: str

    attached_to: Optional[DataFileAttachedTo] = FieldInfo(alias="attachedTo", default=None)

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


class DataInspectErrorErrorRepair(BaseModel):
    action: str

    hint: str


class DataInspectErrorError(BaseModel):
    code: str

    message: str

    line: Optional[int] = None

    repair: Optional[DataInspectErrorErrorRepair] = None


class DataInspectError(BaseModel):
    code: str

    message: str

    errors: Optional[List[DataInspectErrorError]] = None


class DataManifestCredential(BaseModel):
    name: str

    package_name: str = FieldInfo(alias="packageName")


class DataManifest(BaseModel):
    credentials: Optional[List[DataManifestCredential]] = None

    hosts: Optional[List[str]] = None

    scopes: Optional[List[str]] = None


class DataRequiresSlotUnionMember0(BaseModel):
    kind: Literal["mailbox"]

    many: bool

    name: str


class DataRequiresSlotUnionMember1(BaseModel):
    kind: Literal["mailboxes"]

    many: Literal[False]

    name: str


class DataRequiresSlotUnionMember2(BaseModel):
    kind: Literal["credential"]

    many: bool

    name: str

    package: str


class DataRequiresSlotUnionMember3(BaseModel):
    kind: Literal["credentials"]

    many: Literal[False]

    name: str

    package: str


DataRequiresSlot: TypeAlias = Union[
    DataRequiresSlotUnionMember0,
    DataRequiresSlotUnionMember1,
    DataRequiresSlotUnionMember2,
    DataRequiresSlotUnionMember3,
]


class DataRequires(BaseModel):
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

    slots: Optional[List[DataRequiresSlot]] = None


class Data(BaseModel):
    api_key: DataAPIKey = FieldInfo(alias="apiKey")

    contract_sha256: Optional[str] = FieldInfo(alias="contractSha256", default=None)
    """
    SHA-256 of the RFC 8785 contract (apiKey, datasetKey, inputSchema, manifest,
    outputKind, outputSchema, requires); null until the version is ready.
    """

    created_at: datetime = FieldInfo(alias="createdAt")

    file: Optional[DataFile] = None
    """
    The stored source of this version, as files-api describes it; null when there is
    none.
    """

    function_id: str = FieldInfo(alias="functionId")

    input_schema: Optional[Dict[str, object]] = FieldInfo(alias="inputSchema", default=None)

    inspect_error: Optional[DataInspectError] = FieldInfo(alias="inspectError", default=None)

    manifest: DataManifest

    manifest_sha256: str = FieldInfo(alias="manifestSha256")
    """SHA-256 of the manifest in A1 v2 canonical bytes (code-point key order, ASCII)."""

    output_kind: Optional[str] = FieldInfo(alias="outputKind", default=None)

    output_schema: Optional[Dict[str, object]] = FieldInfo(alias="outputSchema", default=None)

    requires: Optional[DataRequires] = None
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


class VersionRetrieveResponse(BaseModel):
    data: Data
