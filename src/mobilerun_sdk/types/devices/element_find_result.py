# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional

from pydantic import Field as FieldInfo

from ..._models import BaseModel
from .element_match import ElementMatch

__all__ = ["ElementFindResult"]


class ElementFindResult(BaseModel):
    matches: Optional[List[ElementMatch]] = None

    waited_ms: int = FieldInfo(alias="waitedMs")

    schema_: Optional[str] = FieldInfo(alias="$schema", default=None)
    """A URL to the JSON Schema for this object."""

    degraded: Optional[bool] = None

    degraded_reason: Optional[str] = FieldInfo(alias="degradedReason", default=None)

    snapshot_age_ms: Optional[int] = FieldInfo(alias="snapshotAgeMs", default=None)
