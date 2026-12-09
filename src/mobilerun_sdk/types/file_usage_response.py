# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Dict, Optional

from pydantic import Field as FieldInfo

from .._models import BaseModel

__all__ = ["FileUsageResponse", "Data", "DataByPurpose"]


class DataByPurpose(BaseModel):
    reserved_bytes: float = FieldInfo(alias="reservedBytes")

    used_bytes: float = FieldInfo(alias="usedBytes")


class Data(BaseModel):
    by_purpose: Dict[str, DataByPurpose] = FieldInfo(alias="byPurpose")

    included_bytes: Optional[float] = FieldInfo(alias="includedBytes", default=None)

    max_bytes: Optional[float] = FieldInfo(alias="maxBytes", default=None)

    overage_allowed: Optional[bool] = FieldInfo(alias="overageAllowed", default=None)

    reserved_bytes: float = FieldInfo(alias="reservedBytes")

    used_bytes: float = FieldInfo(alias="usedBytes")


class FileUsageResponse(BaseModel):
    data: Data
