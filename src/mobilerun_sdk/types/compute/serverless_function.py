# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Dict, List, Union, Optional
from datetime import datetime
from typing_extensions import Literal, TypeAlias

from pydantic import Field as FieldInfo

from ..._models import BaseModel

__all__ = [
    "ServerlessFunction",
    "LatestVersion",
    "LatestVersionAPIKey",
    "LatestVersionAPIKeyPermissions",
    "LatestVersionAPIKeyFull",
    "LatestVersionFile",
    "LatestVersionFileAttachedTo",
    "LatestVersionInspectError",
    "LatestVersionInspectErrorError",
    "LatestVersionInspectErrorErrorRepair",
    "LatestVersionManifest",
    "LatestVersionManifestCredential",
    "LatestVersionRequires",
    "LatestVersionRequiresSlot",
    "LatestVersionRequiresSlotUnionMember0",
    "LatestVersionRequiresSlotUnionMember1",
    "LatestVersionRequiresSlotUnionMember2",
    "LatestVersionRequiresSlotUnionMember3",
]


class LatestVersionAPIKeyPermissions(BaseModel):
    permissions: Dict[str, List[str]]


class LatestVersionAPIKeyFull(BaseModel):
    full: Literal[True]


LatestVersionAPIKey: TypeAlias = Union[LatestVersionAPIKeyPermissions, LatestVersionAPIKeyFull]


class LatestVersionFileAttachedTo(BaseModel):
    id: str

    type: str


class LatestVersionFile(BaseModel):
    """
    The stored source of this version, as files-api describes it; null when there is none.
    """

    id: str

    attached_to: Optional[LatestVersionFileAttachedTo] = FieldInfo(alias="attachedTo", default=None)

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


class LatestVersionInspectErrorErrorRepair(BaseModel):
    action: str

    hint: str


class LatestVersionInspectErrorError(BaseModel):
    code: str

    message: str

    line: Optional[int] = None

    repair: Optional[LatestVersionInspectErrorErrorRepair] = None


class LatestVersionInspectError(BaseModel):
    code: str

    message: str

    errors: Optional[List[LatestVersionInspectErrorError]] = None


class LatestVersionManifestCredential(BaseModel):
    name: str

    package_name: str = FieldInfo(alias="packageName")


class LatestVersionManifest(BaseModel):
    credentials: Optional[List[LatestVersionManifestCredential]] = None

    hosts: Optional[List[str]] = None

    scopes: Optional[List[str]] = None


class LatestVersionRequiresSlotUnionMember0(BaseModel):
    kind: Literal["mailbox"]

    many: bool

    name: str


class LatestVersionRequiresSlotUnionMember1(BaseModel):
    kind: Literal["mailboxes"]

    many: Literal[False]

    name: str


class LatestVersionRequiresSlotUnionMember2(BaseModel):
    kind: Literal["credential"]

    many: bool

    name: str

    package: str


class LatestVersionRequiresSlotUnionMember3(BaseModel):
    kind: Literal["credentials"]

    many: Literal[False]

    name: str

    package: str


LatestVersionRequiresSlot: TypeAlias = Union[
    LatestVersionRequiresSlotUnionMember0,
    LatestVersionRequiresSlotUnionMember1,
    LatestVersionRequiresSlotUnionMember2,
    LatestVersionRequiresSlotUnionMember3,
]


class LatestVersionRequires(BaseModel):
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

    slots: Optional[List[LatestVersionRequiresSlot]] = None


class LatestVersion(BaseModel):
    api_key: LatestVersionAPIKey = FieldInfo(alias="apiKey")

    contract_sha256: Optional[str] = FieldInfo(alias="contractSha256", default=None)
    """
    SHA-256 of the RFC 8785 contract (apiKey, datasetKey, inputSchema, manifest,
    outputKind, outputSchema, requires); null until the version is ready.
    """

    created_at: datetime = FieldInfo(alias="createdAt")

    file: Optional[LatestVersionFile] = None
    """
    The stored source of this version, as files-api describes it; null when there is
    none.
    """

    function_id: str = FieldInfo(alias="functionId")

    input_schema: Optional[Dict[str, object]] = FieldInfo(alias="inputSchema", default=None)

    inspect_error: Optional[LatestVersionInspectError] = FieldInfo(alias="inspectError", default=None)

    manifest: LatestVersionManifest

    manifest_sha256: str = FieldInfo(alias="manifestSha256")
    """SHA-256 of the manifest in A1 v2 canonical bytes (code-point key order, ASCII)."""

    output_kind: Optional[str] = FieldInfo(alias="outputKind", default=None)

    output_schema: Optional[Dict[str, object]] = FieldInfo(alias="outputSchema", default=None)

    requires: Optional[LatestVersionRequires] = None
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


class ServerlessFunction(BaseModel):
    id: str

    agent_releasable: bool = FieldInfo(alias="agentReleasable")

    created_at: datetime = FieldInfo(alias="createdAt")

    description: Optional[str] = None

    effective_version: Optional[int] = FieldInfo(alias="effectiveVersion", default=None)
    """The version that `version: 'latest'` runs now; null when no version can run."""

    latest_ready_version: Optional[int] = FieldInfo(alias="latestReadyVersion", default=None)

    latest_version: Optional[LatestVersion] = FieldInfo(alias="latestVersion", default=None)

    managed_by: Literal["owner", "agent"] = FieldInfo(alias="managedBy")

    name: str

    released_version: Optional[int] = FieldInfo(alias="releasedVersion", default=None)

    release_mode: Literal["automatic", "manual"] = FieldInfo(alias="releaseMode")

    release_revision: int = FieldInfo(alias="releaseRevision")

    updated_at: datetime = FieldInfo(alias="updatedAt")

    version_count: int = FieldInfo(alias="versionCount")
