# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional
from typing_extensions import Literal

from .._models import BaseModel

__all__ = ["RoutineCapacityResponse", "Data"]


class Data(BaseModel):
    included: Optional[int] = None

    remaining: Optional[int] = None

    status: Literal["available", "exhausted"]

    used: int


class RoutineCapacityResponse(BaseModel):
    data: Data
