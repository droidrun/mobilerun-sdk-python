# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from datetime import datetime
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from ..._models import BaseModel

__all__ = [
    "ExecutionRetrieveResponse",
    "Data",
    "DataArtifact",
    "DataArtifactFile",
    "DataArtifactFileAttachedTo",
    "DataDelivery",
    "DataFile",
    "DataFileFile",
    "DataFileFileAttachedTo",
    "DataProgress",
    "DataProgressStep",
    "DataRecording",
    "DataRepair",
    "DataRepairVerdict",
    "DataScreenshot",
]


class DataArtifactFileAttachedTo(BaseModel):
    id: str

    type: str


class DataArtifactFile(BaseModel):
    """The stored file as files-api describes it.

    Null when there is no files-api file for this entry (an older entry without one, or a file files-api no longer returns).
    """

    id: str

    attached_to: Optional[DataArtifactFileAttachedTo] = FieldInfo(alias="attachedTo", default=None)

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


class DataArtifact(BaseModel):
    file: Optional[DataArtifactFile] = None
    """The stored file as files-api describes it.

    Null when there is no files-api file for this entry (an older entry without one,
    or a file files-api no longer returns).
    """

    file_id: Optional[str] = FieldInfo(alias="fileId", default=None)
    """Null for a legacy screenshot that has no files-api File; use screenshotId."""

    kind: str
    """The producer's role for the file: `output`, `screenshot`, `recording` or `log`.

    A kind added later is returned as it came.
    """

    screenshot_id: Optional[str] = FieldInfo(alias="screenshotId", default=None)
    """
    Legacy screenshot id; image via GET
    /executions/{executionId}/screenshots/{screenshotId}. Null for every files-api
    artifact.
    """

    step_id: Optional[str] = FieldInfo(alias="stepId", default=None)
    """The step that produced the file; null when that step has no stored row."""


class DataDelivery(BaseModel):
    artifact: Literal["recording", "file", "screenshot"]

    destination: Literal["mobilerun", "one_drive", "google_drive"]

    error_code: Optional[str] = FieldInfo(alias="errorCode", default=None)

    filename: str

    finished_at: Optional[datetime] = FieldInfo(alias="finishedAt", default=None)

    folder: Optional[str] = None

    started_at: Optional[datetime] = FieldInfo(alias="startedAt", default=None)

    status: Literal["waiting", "uploading", "succeeded", "failed", "unknown", "cancelled"]

    step_index: Optional[int] = FieldInfo(alias="stepIndex", default=None)

    web_url: Optional[str] = FieldInfo(alias="webUrl", default=None)


class DataFileFileAttachedTo(BaseModel):
    id: str

    type: str


class DataFileFile(BaseModel):
    """The stored file as files-api describes it.

    Null when there is no files-api file for this entry (an older entry without one, or a file files-api no longer returns).
    """

    id: str

    attached_to: Optional[DataFileFileAttachedTo] = FieldInfo(alias="attachedTo", default=None)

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


class DataFile(BaseModel):
    file: Optional[DataFileFile] = None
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


class DataProgressStep(BaseModel):
    finished_at: Optional[datetime] = FieldInfo(alias="finishedAt", default=None)

    index: int

    method: str
    """Deprecated: use uses."""

    name: str

    service: str
    """Deprecated: use uses."""

    session_id: Optional[str] = FieldInfo(alias="sessionId", default=None)

    started_at: Optional[datetime] = FieldInfo(alias="startedAt", default=None)

    status: Literal["pending", "running", "success", "failed", "skipped", "cancelled"]

    uses: Optional[str] = None
    """Authored step name; null when this step has no name.

    Includes hidden executable steps.
    """

    attempt: Optional[int] = None
    """
    Zero-based retry attempt of the execution job during which this step last ran (0
    = initial attempt). Not a per-step retry counter; may undercount after crash
    recovery.
    """


class DataProgress(BaseModel):
    """Live progress; null for runs started before this feature."""

    current_index: Optional[int] = FieldInfo(alias="currentIndex", default=None)

    steps: List[DataProgressStep]

    total: int


class DataRecording(BaseModel):
    id: str

    attempt: int

    child_index: int = FieldInfo(alias="childIndex")

    flow_action_id: Optional[str] = FieldInfo(alias="flowActionId", default=None)

    iteration_index: int = FieldInfo(alias="iterationIndex")

    last_error: Optional[str] = FieldInfo(alias="lastError", default=None)

    parent_index: int = FieldInfo(alias="parentIndex")

    recording_device_id: Optional[str] = FieldInfo(alias="recordingDeviceId", default=None)

    recording_id: Optional[str] = FieldInfo(alias="recordingId", default=None)

    scope: Literal["flow", "step"]

    started_at: Optional[datetime] = FieldInfo(alias="startedAt", default=None)

    status: Literal["starting", "recording", "stopping", "stopped", "failed"]

    step_index: int = FieldInfo(alias="stepIndex")

    stopped_at: Optional[datetime] = FieldInfo(alias="stoppedAt", default=None)


class DataRepairVerdict(BaseModel):
    outcome: Literal["ok", "flaky", "broken"]

    summary: str

    reason: Optional[str] = None


class DataRepair(BaseModel):
    chat_session_id: Optional[str] = FieldInfo(alias="chatSessionId", default=None)

    episode: int

    episode_id: str = FieldInfo(alias="episodeId")

    status: Literal["pending", "running", "canary", "promoting", "repaired", "failed", "escalated"]

    terminal: bool

    verdict: Optional[DataRepairVerdict] = None


class DataScreenshot(BaseModel):
    id: str

    captured_at: Optional[datetime] = FieldInfo(alias="capturedAt", default=None)

    iteration_index: int = FieldInfo(alias="iterationIndex")

    mime_type: str = FieldInfo(alias="mimeType")

    seq: int

    source: Literal["task", "agent", "recording"]

    step_index: int = FieldInfo(alias="stepIndex")

    step_name: str = FieldInfo(alias="stepName")


class Data(BaseModel):
    id: str

    agent_id: Optional[str] = FieldInfo(alias="agentId", default=None)
    """Current agent assignment of the owner-scoped parent flow; null when unassigned."""

    artifact_issues: List[Literal["artifact_limit_reached", "files_unavailable"]] = FieldInfo(alias="artifactIssues")

    artifacts: List[DataArtifact]
    """
    Every file of this run: the files the steps produced, the uploads and agent
    outputs of runs from before artifacts (`output`, no `stepId`, listed once), and
    the legacy screenshots of runs that stored them before screenshots became Files.
    Those come after the other artifacts in the order of `files`; screenshots follow
    in capture order.
    """

    batch_id: Optional[str] = FieldInfo(alias="batchId", default=None)
    """Flow batch this execution ran an item of; null for every other run."""

    batch_item_index: Optional[int] = FieldInfo(alias="batchItemIndex", default=None)
    """Index of the batch item this execution ran; null when `batchId` is null."""

    created_by: Optional[str] = FieldInfo(alias="createdBy", default=None)

    deliveries: List[DataDelivery]
    """
    OneDrive/Google Drive delivery lifecycle for this run's recording, file, and
    screenshot uploads, ordered by startedAt. Empty when the flow has no delivery
    configured.
    """

    device_id: Optional[str] = FieldInfo(alias="deviceId", default=None)
    """Device this execution targets (the job's deviceId).

    Null for device-less (event-only) runs.
    """

    enqueued_at: Optional[datetime] = FieldInfo(alias="enqueuedAt", default=None)
    """When the execution was enqueued; fixed for the life of the execution.

    Null on executions created before this field was recorded.
    """

    error: Optional[str] = None

    event_id: Optional[str] = FieldInfo(alias="eventId", default=None)

    files: List[DataFile]
    """Deprecated: use artifacts.

    Files produced by files.upload steps, plus files an agent.run step reported on
    its terminal response (agent-created output or a workflow upload minted during
    the turn); derived server-side at read time.
    """

    finished_at: Optional[datetime] = FieldInfo(alias="finishedAt", default=None)

    flow_id: str = FieldInfo(alias="flowId")

    flow_name: Optional[str] = FieldInfo(alias="flowName", default=None)

    invocation_id: Optional[str] = FieldInfo(alias="invocationId", default=None)
    """Client/verify invocation key this row belongs to.

    Set on live custom fires (one row per device fan-out) and on verification runs;
    null for event/schedule live rows.
    """

    kind: Literal["live", "dry_run", "verification"]

    progress: Optional[DataProgress] = None
    """Live progress; null for runs started before this feature."""

    recording_device_id: Optional[str] = FieldInfo(alias="recordingDeviceId", default=None)

    recording_id: Optional[str] = FieldInfo(alias="recordingId", default=None)
    """Device recording id for this execution, set once recording starts.

    Null when the flow has recording disabled, no device is bound, or the recording
    failed to start.
    """

    recordings: List[DataRecording]
    """Durable recording segments ordered by step/loop coordinate and retry attempt.

    Whole-flow recordings use -1 for every coordinate.
    """

    repair: Optional[DataRepair] = None

    screenshots: List[DataScreenshot]
    """Deprecated: use artifacts.

    Compatibility projection of legacy screenshots and screenshot artifacts, ordered
    by seq. Use artifacts for File metadata. Image bytes are never returned here —
    fetch a fresh signed URL via GET /executions/{id}/screenshots/{screenshotId}.
    """

    started_at: Optional[datetime] = FieldInfo(alias="startedAt", default=None)
    """When the execution started running.

    Null while it waits and for an execution that never started.
    """

    status: Optional[Literal["pending", "running", "success", "failed", "cancelled", "skipped", "invalid"]] = None

    terminal: bool
    """
    True once the execution can no longer change status (success, failed, cancelled,
    skipped or invalid).
    """

    trigger_id: str = FieldInfo(alias="triggerId")

    trigger_name: Optional[str] = FieldInfo(alias="triggerName", default=None)

    waiting_reason: Optional[
        Literal[
            "starting",
            "phone_busy",
            "previous_run_active",
            "phone_not_ready",
            "no_free_phone",
            "repair_in_progress",
            "batch_paused",
            "queued",
        ]
    ] = FieldInfo(alias="waitingReason", default=None)
    """
    Why a pending run has not started yet: the current phone state when the phone is
    busy, otherwise the last reason the dispatcher observed (may lag up to one
    dispatcher pass); null for every other execution. starting: a phone is being
    prepared, a start is being given back, or the job is submitted. phone_busy: the
    phone this execution needs is running another execution or held by another task.
    previous_run_active: an earlier run of the same flow is still active.
    phone_not_ready: the phone was last observed not ready and is retried shortly.
    no_free_phone: every phone of the batch pool was last observed busy.
    repair_in_progress: the flow was last observed being repaired. batch_paused: the
    batch was last observed not admitting runs. queued: waiting its turn.
    """

    result: Optional[object] = None
    """Opaque result blob ({ steps: [...] } or historical dry-run { actions: [...] }).

    Steps and nested loop/action children carry `uses` (authored step name,
    including hidden executable steps; null when unavailable). Admin execution list
    responses do not carry `uses`. The retained `service` and `method` fields are
    deprecated; use `uses`. Each step additionally carries a `verdict` field ({
    outcome, summary, reason? } | null) when it is an agent.run step that opted into
    a verdict — null otherwise. Steps of current executions also carry a `status`
    string (e.g. success/failed/stopped); it is optional and absent on older
    executions, so clients must not assume its presence. With `include=input` on the
    detail request each step (loop children included) also carries `input`; see that
    parameter. Function steps carry `marketplace`: true when the run belongs to a
    function of another organisation.
    """


class ExecutionRetrieveResponse(BaseModel):
    data: Data
