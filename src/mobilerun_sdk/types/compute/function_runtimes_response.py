# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from ..._models import BaseModel

__all__ = ["FunctionRuntimesResponse", "Data", "DataItem", "DataItemPackages"]


class DataItemPackages(BaseModel):
    """Versions of the Mobilerun packages installed in the runtime."""

    mobilerun_core: str = FieldInfo(alias="mobilerun-core")

    mobilerun_functions: str = FieldInfo(alias="mobilerun-functions")

    mobilerun_sdk: str = FieldInfo(alias="mobilerun-sdk")


class DataItem(BaseModel):
    id: str
    """Value of `runtimeVersion` when creating a function, version or validation."""

    default: bool
    """Whether new versions get this runtime when `runtimeVersion` is omitted."""

    packages: DataItemPackages
    """Versions of the Mobilerun packages installed in the runtime."""

    python: str

    status: Literal["supported", "deprecated"]
    """
    A deprecated runtime keeps running its versions but cannot be chosen for a new
    one.
    """


class Data(BaseModel):
    items: List[DataItem]


class FunctionRuntimesResponse(BaseModel):
    data: Data
