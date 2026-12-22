# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from .._models import BaseModel

__all__ = [
    "CommerceBalanceResponse",
    "Entitlement",
    "Usage",
    "UsageCategory",
    "UsageCurrentPlan",
    "UsagePeriod",
    "UsageRecommendedPlan",
    "UsageSpending",
    "UsageSpendingCapsUsd",
]


class Entitlement(BaseModel):
    entitled: bool

    granted: float

    key: str

    label: str

    next_reset_at: Optional[float] = FieldInfo(alias="nextResetAt", default=None)

    remaining: float

    unlimited: bool

    used: float


class UsageCategory(BaseModel):
    included: Optional[float] = None

    included_used: Optional[float] = FieldInfo(alias="includedUsed", default=None)

    key: Literal["minutes", "credits", "traffic"]

    label: str

    overage_allowed: bool = FieldInfo(alias="overageAllowed")

    overage_cap: Optional[float] = FieldInfo(alias="overageCap", default=None)

    overage_used: Optional[float] = FieldInfo(alias="overageUsed", default=None)

    remaining: Optional[float] = None

    status: Literal["included", "near_included_limit", "payg", "covered_by_credits", "limit_reached", "unavailable"]

    unit: str

    unit_price: Optional[float] = FieldInfo(alias="unitPrice", default=None)


class UsageCurrentPlan(BaseModel):
    name: str


class UsagePeriod(BaseModel):
    end: float

    start: float


class UsageRecommendedPlan(BaseModel):
    name: str


class UsageSpendingCapsUsd(BaseModel):
    credits: Optional[float] = None

    minutes: Optional[float] = None

    traffic: Optional[float] = None


class UsageSpending(BaseModel):
    caps_usd: Optional[UsageSpendingCapsUsd] = FieldInfo(alias="capsUsd", default=None)


class Usage(BaseModel):
    categories: List[UsageCategory]

    current_plan: Optional[UsageCurrentPlan] = FieldInfo(alias="currentPlan", default=None)

    period: Optional[UsagePeriod] = None

    recommended_plan: Optional[UsageRecommendedPlan] = FieldInfo(alias="recommendedPlan", default=None)

    spending: Optional[UsageSpending] = None


class CommerceBalanceResponse(BaseModel):
    entitlements: List[Entitlement]

    usage: Optional[Usage] = None
