# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from datetime import datetime
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from .._models import BaseModel
from .shared.meta import Meta

__all__ = ["DeviceListResponse", "Item"]


class Item(BaseModel):
    id: str

    active_task_id: str = FieldInfo(alias="activeTaskId")

    assigned_at: Optional[datetime] = FieldInfo(alias="assignedAt", default=None)

    created_at: datetime = FieldInfo(alias="createdAt")

    name: str

    platform: Literal["android", "ios"]
    """Operating system the device runs."""

    state: str

    state_message: str = FieldInfo(alias="stateMessage")

    stream_url: str = FieldInfo(alias="streamUrl")

    task_count: int = FieldInfo(alias="taskCount")

    terminates_at: Optional[datetime] = FieldInfo(alias="terminatesAt", default=None)

    type: str

    updated_at: datetime = FieldInfo(alias="updatedAt")

    schema_: Optional[str] = FieldInfo(alias="$schema", default=None)
    """A URL to the JSON Schema for this object."""

    billing_strategy: Optional[Literal["subscription", "minute"]] = FieldInfo(alias="billingStrategy", default=None)
    """
    How the device is billed: the mode resolved when the device was admitted (never
    auto). subscription: the device uses a slot from a subscription. minute: the
    device is billed for each minute it is ready.
    """

    created_by: Optional[str] = FieldInfo(alias="createdBy", default=None)

    idle_timeout_default_minutes: Optional[int] = FieldInfo(alias="idleTimeoutDefaultMinutes", default=None)
    """
    The idle timeout this device gets when its own setting is cleared (PUT
    idle-timeout with minutes null): the workspace setting when it is set, otherwise
    the platform default. Omitted when that is off or does not apply to this device.
    """

    idle_timeout_minutes: Optional[int] = FieldInfo(alias="idleTimeoutMinutes", default=None)
    """
    The effective idle timeout: minutes without client activity after which the
    device is stopped automatically (state stopped, stopReason IDLE_TIMEOUT). It is
    the device's own setting when one exists, otherwise the workspace setting (PUT
    /devices/idle-timeout), otherwise the platform default; the last two apply to
    pay-as-you-go (minute-billed) devices that can be stopped. Omitted while no idle
    timer applies (explicitly turned off, or no workspace setting or default for
    this device). Change the device's own setting with PUT
    /devices/{deviceId}/idle-timeout.
    """

    idle_timeout_source: Optional[Literal["device", "workspace", "default"]] = FieldInfo(
        alias="idleTimeoutSource", default=None
    )
    """
    Where idleTimeoutMinutes comes from: device = the device's own setting (also
    when it is off), workspace = the workspace setting (also when it is off),
    default = the platform default. The order is device, workspace, platform
    default. Omitted when no idle timer can apply.
    """

    last_activity_at: Optional[datetime] = FieldInfo(alias="lastActivityAt", default=None)
    """When the device last had client activity (RFC 3339).

    Tracked only while the idle timer is on, to about one minute of precision;
    omitted otherwise.
    """

    owner_id: Optional[str] = FieldInfo(alias="ownerId", default=None)

    provider_id: Optional[str] = FieldInfo(alias="providerId", default=None)

    region: Optional[str] = None
    """Hardware region (GET /regions)."""

    stop_reason: Optional[
        Literal[
            "STOP_REQUESTED",
            "MINUTE_BALANCE_EXHAUSTED",
            "RESOURCE_EXHAUSTED",
            "SUBSCRIPTION_REQUIRED",
            "PAYMENT_REQUIRED",
            "DEVICE_OPERATION_FAILED",
            "DEVICE_LEFT",
            "IDLE_TIMEOUT",
            "PROXY_UNREACHABLE",
            "PROXY_DENIED",
            "CONNECT_PROXY_DATA_EXHAUSTED",
        ]
    ] = FieldInfo(alias="stopReason", default=None)
    """Why the device was last stopped.

    Present only while state is stopped; clients should use this value instead of
    parsing stateMessage.
    """

    stop_reason_at: Optional[datetime] = FieldInfo(alias="stopReasonAt", default=None)
    """When the stop reason was recorded (RFC 3339).

    Present only while state is stopped and a reason is recorded.
    """

    stream_token: Optional[str] = FieldInfo(alias="streamToken", default=None)
    """
    Deprecated: mint a short-lived stream token with client.streamTokens.create
    (POST /v1/identity/stream-keys) instead.
    """

    user_id: Optional[str] = FieldInfo(alias="userId", default=None)
    """Deprecated: use ownerId/createdBy."""


class DeviceListResponse(BaseModel):
    items: Optional[List[Item]] = None

    pagination: Meta

    schema_: Optional[str] = FieldInfo(alias="$schema", default=None)
    """A URL to the JSON Schema for this object."""
