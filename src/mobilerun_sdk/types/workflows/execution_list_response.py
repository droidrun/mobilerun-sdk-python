# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from datetime import datetime
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from ..._models import BaseModel
from ..shared.pagination import Pagination

__all__ = ["ExecutionListResponse", "Item", "ItemRecording"]


class ItemRecording(BaseModel):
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


class Item(BaseModel):
    id: str

    agent_id: Optional[str] = FieldInfo(alias="agentId", default=None)
    """
    Agent the run's flow is assigned to now (the flow's `agentId`); null when the
    flow has no agent or no longer exists.
    """

    batch_id: Optional[str] = FieldInfo(alias="batchId", default=None)
    """Flow batch this execution ran an item of; null for every other run."""

    batch_item_index: Optional[int] = FieldInfo(alias="batchItemIndex", default=None)
    """Index of the batch item this execution ran; null when `batchId` is null."""

    created_by: Optional[str] = FieldInfo(alias="createdBy", default=None)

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

    finished_at: Optional[datetime] = FieldInfo(alias="finishedAt", default=None)

    flow_archived: bool = FieldInfo(alias="flowArchived")
    """True when the run's flow is deleted, archived or no longer exists."""

    flow_id: str = FieldInfo(alias="flowId")

    flow_name: Optional[str] = FieldInfo(alias="flowName", default=None)

    invocation_id: Optional[str] = FieldInfo(alias="invocationId", default=None)
    """Client/verify invocation key this row belongs to.

    Set on live custom fires (one row per device fan-out) and on verification runs;
    null for event/schedule live rows.
    """

    kind: Literal["live", "dry_run", "verification"]

    recording_device_id: Optional[str] = FieldInfo(alias="recordingDeviceId", default=None)

    recording_id: Optional[str] = FieldInfo(alias="recordingId", default=None)
    """Device recording id for this execution, set once recording starts.

    Null when the flow has recording disabled, no device is bound, or the recording
    failed to start.
    """

    recordings: List[ItemRecording]
    """Durable recording segments ordered by step/loop coordinate and retry attempt.

    Whole-flow recordings use -1 for every coordinate.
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


class ExecutionListResponse(BaseModel):
    items: List[Item]

    pagination: Pagination
