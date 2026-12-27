# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Dict, List, Optional
from datetime import datetime
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from ..._models import BaseModel

__all__ = [
    "EventDryRunResponse",
    "Data",
    "DataMatchedFlow",
    "DataMatchedFlowAction",
    "DataMatchedFlowFlow",
    "DataMatchedFlowFlowDelivery",
    "DataMatchedFlowFlowDeliveryRecording",
    "DataMatchedFlowFlowDeviceHealth",
    "DataMatchedFlowFlowRecordingPolicy",
    "DataMatchedFlowGates",
    "DataMatchedFlowTrigger",
    "DataMatchedFlowTriggerScheduleRule",
    "DataMatchedFlowTriggerScheduleRuleJitter",
    "DataValidation",
    "DataValidationError",
]


class DataMatchedFlowAction(BaseModel):
    continue_on_error: bool = FieldInfo(alias="continueOnError")

    flow_action_id: str = FieldInfo(alias="flowActionId")

    key: str

    method: str
    """Deprecated: use uses."""

    name: str

    recording_enabled: bool = FieldInfo(alias="recordingEnabled")

    service: str
    """Deprecated: use uses."""

    uses: Optional[str] = None
    """Authored step name; null when this step has no name.

    Includes hidden executable steps.
    """

    children: Optional[List[object]] = None
    """
    Nested child actions (loop/branch bodies), each the same shape as a
    ResolvedAction, including nullable uses and deprecated service/method.
    """

    params: Optional[Dict[str, object]] = None


class DataMatchedFlowFlowDeliveryRecording(BaseModel):
    filename: str


class DataMatchedFlowFlowDelivery(BaseModel):
    destination: Literal["mobilerun", "one_drive", "google_drive"]

    folder: Optional[str] = None
    """Absolute destination folder.

    For destination mobilerun, a folder turns on saving a copy of the run's
    recording, screenshots and files.upload outputs in Mobilerun storage under that
    folder (counts against storage). May contain {{meta.<name>}} (for example
    {{meta.shortDate}} = YYMMDD, {{meta.fileTime}} = HH-mm, in the trigger timezone)
    and {{event.payload.<field>}} placeholders, resolved once per run so every
    artifact of that run lands in the same folder. Each substituted value must be a
    single safe folder name (no "/", "\", "..", control characters); otherwise
    delivery fails with invalid_delivery_folder. For OneDrive and Google Drive,
    screenshots are delivered directly into the resolved folder with a placeholder
    folder, and into a per-run "<flow>-<timestamp>-<id>-screenshots" subfolder with
    a static folder. Mobilerun copies always go directly into the folder.
    """

    recording: Optional[DataMatchedFlowFlowDeliveryRecording] = None

    screenshots: Optional[object] = None


class DataMatchedFlowFlowDeviceHealth(BaseModel):
    device_id: str = FieldInfo(alias="deviceId")

    reason: Literal["device_not_found", "permission_denied", "device_terminated"]
    """
    device_not_found: the phone no longer exists; permission_denied: it no longer
    belongs to the owner; device_terminated: it was terminated.
    """

    since: Optional[datetime] = None
    """Start of the current unavailable episode; repeated failures keep it."""

    status: Literal["unavailable"]


class DataMatchedFlowFlowRecordingPolicy(BaseModel):
    mode: Literal["off", "flow", "selected_steps"]


class DataMatchedFlowFlow(BaseModel):
    id: str

    agent_id: Optional[str] = FieldInfo(alias="agentId", default=None)

    archived_at: Optional[datetime] = FieldInfo(alias="archivedAt", default=None)

    blocked_at: Optional[datetime] = FieldInfo(alias="blockedAt", default=None)

    block_source: Optional[Literal["phones", "failures", "config"]] = FieldInfo(alias="blockSource", default=None)
    """
    Why the routine is blocked: phones (every phone is unavailable; it unblocks when
    one returns), failures (repeated script failures) or config (invalid
    configuration). Null when not blocked, and for blocks that predate this field.
    """

    consecutive_failures: int = FieldInfo(alias="consecutiveFailures")

    cooldown_scope: Literal["flow", "device"] = FieldInfo(alias="cooldownScope")

    cooldown_seconds: Optional[int] = FieldInfo(alias="cooldownSeconds", default=None)

    created_at: Optional[datetime] = FieldInfo(alias="createdAt", default=None)

    created_by: Optional[str] = FieldInfo(alias="createdBy", default=None)

    delivery: Optional[DataMatchedFlowFlowDelivery] = None

    description: Optional[str] = None

    device_health: List[DataMatchedFlowFlowDeviceHealth] = FieldInfo(alias="deviceHealth")
    """
    The phones of this routine that cannot run it right now, one entry each; empty
    when every phone is fine. Runs skip these phones and the routine blocks only
    when none of its phones is left. A phone returns by itself once it is fine
    again. Empty while health monitoring is off.
    """

    device_ids: List[str] = FieldInfo(alias="deviceIds")

    enabled: bool
    """
    Compatibility projection of lifecycleStatus; true only when lifecycleStatus is
    enabled.
    """

    health_monitoring_enabled: bool = FieldInfo(alias="healthMonitoringEnabled")

    last_failure_at: Optional[datetime] = FieldInfo(alias="lastFailureAt", default=None)

    last_failure_code: Optional[
        Literal[
            "device_not_found",
            "device_unavailable",
            "permission_denied",
            "client_error",
            "transient",
            "logic",
            "invalid_config",
        ]
    ] = FieldInfo(alias="lastFailureCode", default=None)
    """Curated flow failure class.

    device_unavailable blocks immediately for a terminated device or a device
    confirmed gone; event deviceState="gone" is triggers-defined for a
    deleted/not-found device.
    """

    last_triggered_at: Optional[datetime] = FieldInfo(alias="lastTriggeredAt", default=None)

    lifecycle_status: Literal["enabled", "disabled", "archived"] = FieldInfo(alias="lifecycleStatus")

    name: str

    notify_on_failure: bool = FieldInfo(alias="notifyOnFailure")

    notify_on_success: bool = FieldInfo(alias="notifyOnSuccess")

    notify_webhook_id: Optional[str] = FieldInfo(alias="notifyWebhookId", default=None)

    owner_id: str = FieldInfo(alias="ownerId")

    owner_wake: Literal["final", "off"] = FieldInfo(alias="ownerWake")
    """Defaults to final."""

    recording_enabled: bool = FieldInfo(alias="recordingEnabled")
    """
    Deprecated: use recordingPolicy.mode ("flow" = recordingEnabled=true, "off" =
    recordingEnabled=false).
    """

    recording_policy: DataMatchedFlowFlowRecordingPolicy = FieldInfo(alias="recordingPolicy")

    result_delivery: Literal["none", "message", "wake"] = FieldInfo(alias="resultDelivery")
    """
    Effective routine result delivery: the stored setting, else message for a chat
    sink, else none.
    """

    save_sandbox_logs: bool = FieldInfo(alias="saveSandboxLogs")

    self_healing_enabled: bool = FieldInfo(alias="selfHealingEnabled")

    self_healing_max_attempts: int = FieldInfo(alias="selfHealingMaxAttempts")

    status: Literal["healthy", "failing", "blocked"]

    template_resolution_version: int = FieldInfo(alias="templateResolutionVersion")
    """
    Always 3: steps are addressed as {{steps.KEY...}}; trigger.payload is not
    available.
    """

    trigger_id: str = FieldInfo(alias="triggerId")

    updated_at: Optional[datetime] = FieldInfo(alias="updatedAt", default=None)

    user_id: str = FieldInfo(alias="userId")
    """Deprecated: use ownerId (tenancy) / createdBy (actor)."""


class DataMatchedFlowGates(BaseModel):
    blocked: bool

    cooldown_active: Optional[bool] = FieldInfo(alias="cooldownActive", default=None)

    device_attached: bool = FieldInfo(alias="deviceAttached")

    device_ids: List[str] = FieldInfo(alias="deviceIds")

    enabled: bool


class DataMatchedFlowTriggerScheduleRuleJitter(BaseModel):
    """Optional per-occurrence random window around the nominal schedule time"""

    after_minutes: Optional[int] = FieldInfo(alias="afterMinutes", default=None)

    before_minutes: Optional[int] = FieldInfo(alias="beforeMinutes", default=None)


class DataMatchedFlowTriggerScheduleRule(BaseModel):
    type: Literal["once", "cron", "recurring"]

    date_time: Optional[str] = FieldInfo(alias="dateTime", default=None)
    """ISO 8601 datetime (for type=once)"""

    expression: Optional[str] = None
    """Cron expression (for type=cron)"""

    jitter: Optional[DataMatchedFlowTriggerScheduleRuleJitter] = None
    """Optional per-occurrence random window around the nominal schedule time"""

    rrule: Optional[str] = None
    """RRULE string (for type=recurring)"""


class DataMatchedFlowTrigger(BaseModel):
    id: str

    activation: Literal["event", "schedule", "custom"]

    created_at: Optional[datetime] = FieldInfo(alias="createdAt", default=None)

    created_by: Optional[str] = FieldInfo(alias="createdBy", default=None)

    custom_payload_schema: Optional[Dict[str, object]] = FieldInfo(alias="customPayloadSchema", default=None)

    description: Optional[str] = None

    event_type: Optional[str] = FieldInfo(alias="eventType", default=None)

    name: str

    owner_id: str = FieldInfo(alias="ownerId")

    payload: Optional[Dict[str, object]] = None

    schedule_rule: DataMatchedFlowTriggerScheduleRule = FieldInfo(alias="scheduleRule")

    timezone: Optional[str] = None

    updated_at: Optional[datetime] = FieldInfo(alias="updatedAt", default=None)

    user_id: str = FieldInfo(alias="userId")
    """Deprecated: use ownerId (tenancy) / createdBy (actor)."""

    conditions: Optional[object] = None

    next_fire_time: Optional[str] = FieldInfo(alias="nextFireTime", default=None)


class DataMatchedFlow(BaseModel):
    actions: List[DataMatchedFlowAction]

    flow: DataMatchedFlowFlow

    gates: DataMatchedFlowGates

    trigger: DataMatchedFlowTrigger

    would_fire: bool = FieldInfo(alias="wouldFire")


class DataValidationError(BaseModel):
    field: str

    message: str


class DataValidation(BaseModel):
    valid: bool

    errors: Optional[List[DataValidationError]] = None


class Data(BaseModel):
    matched_flows: List[DataMatchedFlow] = FieldInfo(alias="matchedFlows")

    validation: DataValidation


class EventDryRunResponse(BaseModel):
    data: Data
