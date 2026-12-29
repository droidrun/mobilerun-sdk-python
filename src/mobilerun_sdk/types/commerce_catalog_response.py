# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from .._models import BaseModel

__all__ = [
    "CommerceCatalogResponse",
    "Offer",
    "OfferAvailability",
    "OfferInclude",
    "OfferIncludeOverage",
    "OfferIncludeReset",
    "OfferPrice",
]


class OfferAvailability(BaseModel):
    countries: Optional[List[str]] = None

    in_stock: bool = FieldInfo(alias="inStock")


class OfferIncludeOverage(BaseModel):
    amount: float

    billing_units: float = FieldInfo(alias="billingUnits")


class OfferIncludeReset(BaseModel):
    interval: Literal["minute", "hour", "day", "week", "month", "quarter", "semi_annual", "year"]

    interval_count: float = FieldInfo(alias="intervalCount")


class OfferInclude(BaseModel):
    included: Optional[float] = None

    key: str

    label: Optional[str] = None

    overage: Optional[OfferIncludeOverage] = None

    reset: Optional[OfferIncludeReset] = None

    unlimited: bool


class OfferPrice(BaseModel):
    amount: float

    interval: Literal["one_off", "week", "month", "quarter", "semi_annual", "year"]

    interval_count: float = FieldInfo(alias="intervalCount")


class Offer(BaseModel):
    availability: Optional[OfferAvailability] = None

    category: str

    includes: List[OfferInclude]

    kind: Literal["plan", "add_on"]

    name: str

    price: Optional[OfferPrice] = None

    variant_of: Optional[str] = FieldInfo(alias="variantOf", default=None)


class CommerceCatalogResponse(BaseModel):
    currency: str

    offers: List[Offer]
