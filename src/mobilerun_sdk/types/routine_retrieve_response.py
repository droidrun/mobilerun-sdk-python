# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from datetime import datetime
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from .._models import BaseModel

__all__ = [
    "RoutineRetrieveResponse",
    "Data",
    "DataCapabilities",
    "DataCapabilitiesRun",
    "DataCapabilitiesRunBlocker",
    "DataCapabilitiesSchedule",
    "DataCapabilitiesScheduleBlocker",
    "DataDelivery",
    "DataDeliveryRecording",
    "DataDeviceHealth",
    "DataHealth",
    "DataRecordingPolicy",
]


class DataCapabilitiesRunBlocker(BaseModel):
    code: Literal["flow_blocked", "flow_has_no_steps", "flow_disabled", "device_required", "device_unavailable"]


class DataCapabilitiesRun(BaseModel):
    blockers: List[DataCapabilitiesRunBlocker]
    """
    Reasons Run now would not start a run, in the order the operation checks them;
    empty when ready.
    """

    ready: bool


class DataCapabilitiesScheduleBlocker(BaseModel):
    code: Literal["flow_blocked", "flow_has_no_steps", "scheduled_run_limit_reached"]


class DataCapabilitiesSchedule(BaseModel):
    blockers: List[DataCapabilitiesScheduleBlocker]
    """Reasons scheduling a run is refused; empty when ready.

    A disabled routine can still be scheduled.
    """

    ready: bool


class DataCapabilities(BaseModel):
    run: DataCapabilitiesRun

    schedule: DataCapabilitiesSchedule


class DataDeliveryRecording(BaseModel):
    filename: str


class DataDelivery(BaseModel):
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

    recording: Optional[DataDeliveryRecording] = None

    screenshots: Optional[object] = None


class DataDeviceHealth(BaseModel):
    device_id: str = FieldInfo(alias="deviceId")

    reason: Literal["device_not_found", "permission_denied", "device_terminated"]
    """
    device_not_found: the phone no longer exists; permission_denied: it no longer
    belongs to the owner; device_terminated: it was terminated.
    """

    since: Optional[datetime] = None
    """Start of the current unavailable episode; repeated failures keep it."""

    status: Literal["unavailable"]


class DataHealth(BaseModel):
    auto_block_enabled: bool = FieldInfo(alias="autoBlockEnabled")
    """
    Whether automatic health-status transitions are enabled; healthMonitoringEnabled
    must also be true.
    """

    block_threshold: int = FieldInfo(alias="blockThreshold")

    failing_threshold: int = FieldInfo(alias="failingThreshold")

    max_attempts_default: int = FieldInfo(alias="maxAttemptsDefault")
    """Default for new routines; this flow uses selfHealingMaxAttempts."""

    permanent_failure_codes: List[
        Optional[
            Literal[
                "device_not_found",
                "device_unavailable",
                "permission_denied",
                "client_error",
                "transient",
                "logic",
                "invalid_config",
            ]
        ]
    ] = FieldInfo(alias="permanentFailureCodes")
    """
    Permanent failure classes count toward the thresholds; invalid_config, preflight
    device_not_found, and device_unavailable with a terminated or confirmed gone
    device block immediately. Event deviceState="gone" is triggers-defined for a
    deleted/not-found device. Other device_unavailable states use normal thresholds;
    transient never counts.
    """

    self_healing_eligible: bool = FieldInfo(alias="selfHealingEligible")
    """
    Configuration eligibility: health monitoring and self-healing are both enabled,
    and the flow is enabled and not deleted. Actual repair additionally requires an
    enabled repair worker and an eligible script execution/timeout failure.
    """


class DataRecordingPolicy(BaseModel):
    mode: Literal["off", "flow", "selected_steps"]


class Data(BaseModel):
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

    capabilities: DataCapabilities

    consecutive_failures: int = FieldInfo(alias="consecutiveFailures")

    cooldown_scope: Literal["flow", "device"] = FieldInfo(alias="cooldownScope")

    cooldown_seconds: Optional[int] = FieldInfo(alias="cooldownSeconds", default=None)

    created_at: Optional[datetime] = FieldInfo(alias="createdAt", default=None)

    created_by: Optional[str] = FieldInfo(alias="createdBy", default=None)

    delivery: Optional[DataDelivery] = None

    description: Optional[str] = None

    device_health: List[DataDeviceHealth] = FieldInfo(alias="deviceHealth")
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

    health: DataHealth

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

    recording_policy: DataRecordingPolicy = FieldInfo(alias="recordingPolicy")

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


class RoutineRetrieveResponse(BaseModel):
    data: Data
