# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Dict, List, Union, Optional
from datetime import datetime
from typing_extensions import Literal, TypeAlias

from pydantic import Field as FieldInfo

from ..._models import BaseModel

__all__ = [
    "RunRetrieveResponse",
    "Data",
    "DataArtifact",
    "DataLogFile",
    "DataLogFileAttachedTo",
    "DataAPIKey",
    "DataAPIKeyUnionMember0",
    "DataAPIKeyUnionMember1",
]


class DataArtifact(BaseModel):
    file_id: str = FieldInfo(alias="fileId")

    kind: str
    """
    files-api's artifact kind of the File (`output`, `screenshot`, `recording`,
    `log`).
    """


class DataLogFileAttachedTo(BaseModel):
    id: str

    type: str


class DataLogFile(BaseModel):
    """The stored full log, as files-api describes it.

    Null when the run has no stored log file; on start and cancel also when file metadata was temporarily unavailable.
    """

    id: str

    attached_to: Optional[DataLogFileAttachedTo] = FieldInfo(alias="attachedTo", default=None)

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


class DataAPIKeyUnionMember0(BaseModel):
    expires_at: datetime = FieldInfo(alias="expiresAt")

    permissions: Dict[str, List[str]]


class DataAPIKeyUnionMember1(BaseModel):
    expires_at: datetime = FieldInfo(alias="expiresAt")

    full: Literal[True]


DataAPIKey: TypeAlias = Union[DataAPIKeyUnionMember0, DataAPIKeyUnionMember1]


class Data(BaseModel):
    id: str

    artifacts: List[DataArtifact]
    """
    The Files the function registered as artifacts so far, in registration order;
    once the run ended, its uploaded log follows when files-api lists it as an
    artifact. Final once the run ended.
    """

    bindings: Optional[Dict[str, Union[str, List[str]]]] = None

    device_id: Optional[str] = FieldInfo(alias="deviceId", default=None)

    duration_ms: Optional[int] = FieldInfo(alias="durationMs", default=None)

    ended_at: Optional[datetime] = FieldInfo(alias="endedAt", default=None)

    error_code: Optional[
        Literal[
            "function_error",
            "input_invalid",
            "timeout",
            "cancelled",
            "device_lease_lost",
            "sandbox_lost",
            "sandbox_start_failed",
            "function_not_found",
            "consent_required",
            "internal_error",
            "output_invalid",
            "result_too_large",
            "state_too_large",
            "dataset_too_large",
            "executor_unavailable",
        ]
    ] = FieldInfo(alias="errorCode", default=None)

    function_id: str = FieldInfo(alias="functionId")

    input: Dict[str, object]

    log_file: Optional[DataLogFile] = FieldInfo(alias="logFile", default=None)
    """The stored full log, as files-api describes it.

    Null when the run has no stored log file; on start and cancel also when file
    metadata was temporarily unavailable.
    """

    logs: Literal["none", "pending", "available", "gone"]
    """Log readiness is independent of run completion.

    Pending logs have no download link until stored.
    """

    marketplace: bool

    outcome: Optional[Literal["succeeded", "partial", "failed"]] = None

    result: Union[Dict[str, object], List[object], str, float, bool, None] = None

    started_at: Optional[datetime] = FieldInfo(alias="startedAt", default=None)

    status: Literal["running", "done", "failed", "cancelled"]
    """
    Cancellation is terminal only once confirmed; a cancellation request alone
    remains running.
    """

    stderr: str

    stdout: str

    truncated: bool

    used_seconds: Optional[int] = FieldInfo(alias="usedSeconds", default=None)

    version: int

    api_key: Optional[DataAPIKey] = FieldInfo(alias="apiKey", default=None)


class RunRetrieveResponse(BaseModel):
    data: Data
