# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from datetime import datetime

from pydantic import Field as FieldInfo

from .._models import BaseModel

__all__ = ["DeviceStateHistoryResponse", "Device", "DeviceAvailability", "DeviceInterval"]


class DeviceAvailability(BaseModel):
    available_seconds: float = FieldInfo(alias="availableSeconds")

    eligible_seconds: float = FieldInfo(alias="eligibleSeconds")

    ratio: Optional[float] = None


class DeviceInterval(BaseModel):
    from_: datetime = FieldInfo(alias="from")

    state: str

    to: datetime


class Device(BaseModel):
    availability: DeviceAvailability

    device_id: str = FieldInfo(alias="deviceId")

    intervals: Optional[List[DeviceInterval]] = None


class DeviceStateHistoryResponse(BaseModel):
    devices: Optional[List[Device]] = None

    from_: datetime = FieldInfo(alias="from")

    to: datetime

    truncated: bool
    """True when device or state-row limits omit results."""

    schema_: Optional[str] = FieldInfo(alias="$schema", default=None)
    """A URL to the JSON Schema for this object."""
