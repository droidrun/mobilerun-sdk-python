# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Dict, List, Optional
from datetime import datetime
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from .._models import BaseModel

__all__ = ["TaskRetrieveResponse", "Task", "TaskCredential", "TaskPendingApproval", "Artifact"]


class TaskCredential(BaseModel):
    credential_names: List[str] = FieldInfo(alias="credentialNames")

    package_name: str = FieldInfo(alias="packageName")


class TaskPendingApproval(BaseModel):
    """A human approval the running task is waiting for."""

    approval_id: str = FieldInfo(alias="approvalId")
    """Identifies the approval"""

    details: Dict[str, object]
    """
    Kind-specific, non-secret context (payment_card: label, secretGroup,
    targetPackage, targetHost?)
    """

    expires_at: datetime = FieldInfo(alias="expiresAt")
    """Without an answer by this time the task fails"""

    kind: str
    """What is being approved, e.g. payment_card; new kinds may be added"""

    device_id: Optional[str] = FieldInfo(alias="deviceId", default=None)
    """Device the task runs on, so a client can show it next to the approval"""


class Task(BaseModel):
    """The task"""

    id: str

    device_id: str = FieldInfo(alias="deviceId")

    display_id: int = FieldInfo(alias="displayId")

    llm_model: str = FieldInfo(alias="llmModel")
    """The LLM model identifier to use for the task (e.g. 'gemini/gemini-2.5-flash')"""

    owner_id: str = FieldInfo(alias="ownerId")

    status: Literal["prepared", "queued", "created", "running", "cancelling", "completed", "failed", "cancelled"]

    task: str

    terminal: bool
    """True once the task has reached a final status."""

    tmp_device: bool = FieldInfo(alias="tmpDevice")

    user_id: str = FieldInfo(alias="userId")
    """Deprecated: use ownerId (tenancy) / createdBy (actor)."""

    accessibility: Optional[bool] = None

    apps: Optional[List[str]] = None

    cancel_requested_at: Optional[datetime] = FieldInfo(alias="cancelRequestedAt", default=None)

    claimed_at: Optional[datetime] = FieldInfo(alias="claimedAt", default=None)

    continue_on_failure: Optional[bool] = FieldInfo(alias="continueOnFailure", default=None)

    created_at: Optional[datetime] = FieldInfo(alias="createdAt", default=None)

    created_by: Optional[str] = FieldInfo(alias="createdBy", default=None)

    credentials: Optional[List[TaskCredential]] = None

    credits_used: Optional[float] = FieldInfo(alias="creditsUsed", default=None)

    dispatched_at: Optional[datetime] = FieldInfo(alias="dispatchedAt", default=None)

    execution_timeout: Optional[int] = FieldInfo(alias="executionTimeout", default=None)

    failure_code: Optional[str] = FieldInfo(alias="failureCode", default=None)
    """Why a failed task failed, as a stable category.

    Known values: device_not_ready: the device could not be acquired;
    device_lookup_failed: the device could not be looked up; device_busy: another
    task held the device past the wait; device_recording_unsupported: the device
    cannot record video as requested; device_lease_lost: the device lease was lost
    during the run; insufficient_credit: credit ran out during the run;
    execution_timeout: the task exceeded its time limit; worker_lost: the worker
    died or could not settle the task; agent_failed: the agent failed or ended
    without a result; task_enqueue_failed: the task could not be queued;
    task_dispatch_failed: the queued task could not be dispatched;
    credential_reference_invalid: a referenced credential is missing or changed;
    credential_service_unavailable: credentials could not be validated;
    payment_cards_unsupported_engine: the agent engine does not support payment
    cards; card_approval_denied: the card approval was denied;
    card_approval_expired: the card approval expired; card_approval_unavailable: the
    card approval could not be requested. Null for tasks that did not fail, were
    cancelled, or failed before this field existed. Open string: new values may be
    added.
    """

    failure_reason_code: Optional[str] = FieldInfo(alias="failureReasonCode", default=None)
    """
    The owning service's code for failureCode, passed through unchanged, for example
    DEVICE_UNAVAILABLE, DEVICE_PARKING, DEVICE_BUSY or DEVICE_RECORDING_UNSUPPORTED
    for the device codes. Null when there is none. Open string: new values may be
    added.
    """

    files: Optional[List[str]] = None

    finished_at: Optional[datetime] = FieldInfo(alias="finishedAt", default=None)

    humanize: Optional[bool] = None
    """Whether human-like input was requested."""

    internal: Optional[bool] = None
    """
    True for a task started by an agent on the owner's behalf (see
    TaskCreate.internal).
    """

    max_steps: Optional[int] = FieldInfo(alias="maxSteps", default=None)

    message: Optional[str] = None

    output: Optional[Dict[str, object]] = None

    output_schema: Optional[Dict[str, object]] = FieldInfo(alias="outputSchema", default=None)

    pending_approval: Optional[TaskPendingApproval] = FieldInfo(alias="pendingApproval", default=None)
    """A human approval the running task is waiting for."""

    reasoning: Optional[bool] = None

    recording_device_id: Optional[str] = FieldInfo(alias="recordingDeviceId", default=None)

    recording_enabled: Optional[bool] = FieldInfo(alias="recordingEnabled", default=None)
    """Record device video for the whole task and persist a retrievable reference"""

    recording_id: Optional[str] = FieldInfo(alias="recordingId", default=None)

    source: Optional[Literal["api", "agent"]] = None
    """
    Where the task came from: 'api' for tasks created via POST /tasks, 'agent' for
    tasks spawned by an agent step or created with internal=true. 'source'
    classifies visibility only: tasks created with internal=true stay controllable
    via this API, while tasks spawned by an agent step are readable (status,
    trajectory, media) but not controllable.
    """

    steps: Optional[int] = None

    stream_url: Optional[str] = FieldInfo(alias="streamUrl", default=None)
    """
    Deprecated: build the stream viewer from deviceId and a stream token from POST
    /v1/identity/stream-keys (SDK: streamTokens.create).
    """

    subagent_model: Optional[str] = FieldInfo(alias="subagentModel", default=None)
    """LLM model used by sub-agent roles: executor, app_opener, structured_output"""

    succeeded: Optional[bool] = None

    temperature: Optional[float] = None
    """Deprecated and ignored. Sampling behavior is controlled by the model provider."""

    updated_at: Optional[datetime] = FieldInfo(alias="updatedAt", default=None)

    visibility: Optional[Literal["owner", "agent"]] = None
    """
    Who may read the task: 'owner' for a normal task, 'agent' for a task started by
    an agent on the owner's behalf (created with internal=true). Null for a task its
    owner cannot read.
    """

    vision: Optional[bool] = None

    vpn_country: Optional[Literal["US", "BR", "FR", "DE", "IN", "JP", "KR", "ZA"]] = FieldInfo(
        alias="vpnCountry", default=None
    )


class Artifact(BaseModel):
    file_id: str = FieldInfo(alias="fileId")

    kind: Literal["screenshot"]


class TaskRetrieveResponse(BaseModel):
    task: Task
    """The task"""

    artifacts: Optional[List[Artifact]] = None
    """The task's screenshot Files in files-api, in index order"""
