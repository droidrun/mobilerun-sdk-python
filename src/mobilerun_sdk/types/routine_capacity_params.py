# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union
from typing_extensions import Literal, Annotated, TypedDict

from .._utils import PropertyInfo

__all__ = ["RoutineCapacityParams"]


class RoutineCapacityParams(TypedDict, total=False):
    agent_id: Annotated[Union[str, Literal["unassigned"]], PropertyInfo(alias="agentId")]
    """Agent UUID or unassigned. Ignored for owner-wide capacity."""
