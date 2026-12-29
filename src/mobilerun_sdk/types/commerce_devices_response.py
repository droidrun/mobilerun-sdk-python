# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional

from pydantic import Field as FieldInfo

from .._models import BaseModel

__all__ = ["CommerceDevicesResponse", "Device", "DevicePrices", "DevicePricesMonthly", "DevicePricesYearly"]


class DevicePricesMonthly(BaseModel):
    amount: float

    currency: str


class DevicePricesYearly(BaseModel):
    amount: float

    currency: str

    monthly_equivalent: float = FieldInfo(alias="monthlyEquivalent")


class DevicePrices(BaseModel):
    monthly: DevicePricesMonthly

    yearly: Optional[DevicePricesYearly] = None


class Device(BaseModel):
    device_type: str = FieldInfo(alias="deviceType")

    display_name: str = FieldInfo(alias="displayName")

    in_stock: bool = FieldInfo(alias="inStock")

    prices: DevicePrices

    purchasable: bool

    regions: List[str]

    sku: str


class CommerceDevicesResponse(BaseModel):
    devices: List[Device]
