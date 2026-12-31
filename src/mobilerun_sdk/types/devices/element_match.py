# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional

from pydantic import Field as FieldInfo

from ..._models import BaseModel

__all__ = ["ElementMatch", "Bounds", "Center"]


class Bounds(BaseModel):
    bottom: int

    left: int

    right: int

    top: int


class Center(BaseModel):
    x: int

    y: int


class ElementMatch(BaseModel):
    id: str

    bounds: Bounds

    center: Optional[Center] = None

    class_name: str = FieldInfo(alias="className")

    description: str

    enabled: bool

    hidden: bool

    offscreen: bool

    text: str
