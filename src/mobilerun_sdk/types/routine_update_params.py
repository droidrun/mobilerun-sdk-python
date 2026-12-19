# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, Iterable, Optional
from typing_extensions import Literal, Required, Annotated, TypedDict

from .._types import SequenceNotStr
from .._utils import PropertyInfo

__all__ = [
    "RoutineUpdateParams",
    "Action",
    "ActionChild",
    "ActionChildOverrides",
    "ActionOverrides",
    "Delivery",
    "DeliveryRecording",
    "RecordingPolicy",
    "Trigger",
    "TriggerConditions",
    "TriggerScheduleRule",
    "TriggerScheduleRuleJitter",
]


class RoutineUpdateParams(TypedDict, total=False):
    actions: Iterable[Action]
    """
    Replaces the whole step list in the same transaction (same rules as PUT
    /flows/{flowId}/actions). Omit to leave the steps untouched.
    """

    cooldown_scope: Annotated[Literal["flow", "device"], PropertyInfo(alias="cooldownScope")]

    cooldown_seconds: Annotated[Optional[int], PropertyInfo(alias="cooldownSeconds")]

    delivery: Optional[Delivery]

    description: str

    device_ids: Annotated[SequenceNotStr[str], PropertyInfo(alias="deviceIds")]

    enabled: bool

    health_monitoring_enabled: Annotated[bool, PropertyInfo(alias="healthMonitoringEnabled")]

    lifecycle_status: Annotated[Literal["enabled", "disabled"], PropertyInfo(alias="lifecycleStatus")]
    """Set the visible agent lifecycle. Archive remains available only through DELETE."""

    name: str

    notify_on_failure: Annotated[bool, PropertyInfo(alias="notifyOnFailure")]

    notify_on_success: Annotated[bool, PropertyInfo(alias="notifyOnSuccess")]

    notify_webhook_id: Annotated[Optional[str], PropertyInfo(alias="notifyWebhookId")]

    owner_wake: Annotated[Literal["final", "off"], PropertyInfo(alias="ownerWake")]
    """Defaults to final."""

    recording_enabled: Annotated[bool, PropertyInfo(alias="recordingEnabled")]
    """Deprecated compatibility field.

    true maps to recordingPolicy.mode="flow"; false maps to "off".
    """

    recording_policy: Annotated[RecordingPolicy, PropertyInfo(alias="recordingPolicy")]

    save_sandbox_logs: Annotated[bool, PropertyInfo(alias="saveSandboxLogs")]

    self_healing_enabled: Annotated[bool, PropertyInfo(alias="selfHealingEnabled")]

    self_healing_max_attempts: Annotated[int, PropertyInfo(alias="selfHealingMaxAttempts")]

    trigger: Trigger
    """Trigger edits applied in the same transaction as the flow fields and `actions`.

    Same rules as PATCH /triggers/{triggerId}. A trigger shared with another routine
    is copied for this routine first. Mutually exclusive with `triggerId`.
    """

    trigger_id: Annotated[str, PropertyInfo(alias="triggerId")]


class ActionChildOverrides(TypedDict, total=False):
    params: Dict[str, object]


class ActionChild(TypedDict, total=False):
    action_id: Required[Annotated[str, PropertyInfo(alias="actionId")]]

    position: Required[int]

    continue_on_error: Annotated[bool, PropertyInfo(alias="continueOnError")]

    key: str
    """
    Stable identifier used by template resolution v2+ to address this step as
    {{key.field}}. Omitted keys are derived from the step name whenever a flow is
    created. For template resolution v3, replacing an existing flow's full action
    tree requires every step to carry an explicit key — a missing key is rejected
    there, not derived, so a name change can never silently move a step's key.
    """

    name_override: Annotated[str, PropertyInfo(alias="nameOverride")]

    overrides: Optional[ActionChildOverrides]

    recording_enabled: Annotated[bool, PropertyInfo(alias="recordingEnabled")]


class ActionOverrides(TypedDict, total=False):
    params: Dict[str, object]


class Action(TypedDict, total=False):
    action_id: Required[Annotated[str, PropertyInfo(alias="actionId")]]

    position: Required[int]

    children: Iterable[ActionChild]

    continue_on_error: Annotated[bool, PropertyInfo(alias="continueOnError")]

    key: str
    """
    Stable identifier used by template resolution v2+ to address this step as
    {{key.field}}. Omitted keys are derived from the step name whenever a flow is
    created. For template resolution v3, replacing an existing flow's full action
    tree requires every step to carry an explicit key — a missing key is rejected
    there, not derived, so a name change can never silently move a step's key.
    """

    name_override: Annotated[str, PropertyInfo(alias="nameOverride")]

    overrides: Optional[ActionOverrides]

    recording_enabled: Annotated[bool, PropertyInfo(alias="recordingEnabled")]


class DeliveryRecording(TypedDict, total=False):
    filename: Required[str]


class Delivery(TypedDict, total=False):
    destination: Required[Literal["mobilerun", "one_drive", "google_drive"]]

    folder: str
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

    recording: DeliveryRecording

    screenshots: object


class RecordingPolicy(TypedDict, total=False):
    mode: Required[Literal["off", "flow", "selected_steps"]]


class TriggerConditions(TypedDict, total=False):
    all: Iterable[object]

    any: Iterable[object]


class TriggerScheduleRuleJitter(TypedDict, total=False):
    """Optional per-occurrence random window around the nominal schedule time"""

    after_minutes: Annotated[int, PropertyInfo(alias="afterMinutes")]

    before_minutes: Annotated[int, PropertyInfo(alias="beforeMinutes")]


class TriggerScheduleRule(TypedDict, total=False):
    type: Required[Literal["once", "cron", "recurring"]]

    date_time: Annotated[str, PropertyInfo(alias="dateTime")]
    """ISO 8601 datetime (for type=once)"""

    expression: str
    """Cron expression (for type=cron)"""

    jitter: TriggerScheduleRuleJitter
    """Optional per-occurrence random window around the nominal schedule time"""

    rrule: str
    """RRULE string (for type=recurring)"""


class Trigger(TypedDict, total=False):
    """Trigger edits applied in the same transaction as the flow fields and `actions`.

    Same rules as PATCH /triggers/{triggerId}. A trigger shared with another routine is copied for this routine first. Mutually exclusive with `triggerId`.
    """

    activation: Literal["event", "schedule", "custom"]

    conditions: Optional[TriggerConditions]

    custom_payload_schema: Annotated[Optional[Dict[str, object]], PropertyInfo(alias="customPayloadSchema")]
    """Optional JSON Schema for validating payloads for custom or schedule triggers"""

    description: str

    event_type: Annotated[str, PropertyInfo(alias="eventType")]

    name: str

    payload: Optional[Dict[str, object]]
    """Stored schedule input values (maximum 1 MiB of JSON); null clears them.

    Requires customPayloadSchema.
    """

    schedule_rule: Annotated[Optional[TriggerScheduleRule], PropertyInfo(alias="scheduleRule")]

    timezone: Optional[str]
