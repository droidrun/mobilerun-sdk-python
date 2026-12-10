# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional

from pydantic import Field as FieldInfo

from .._models import BaseModel

__all__ = ["RoutineTemplateContextResponse", "Data", "DataLoop", "DataRoot", "DataRootShape", "DataStepReference"]


class DataLoop(BaseModel):
    context: List[str]

    item_variable_default: str = FieldInfo(alias="itemVariableDefault")

    name: str


class DataRootShape(BaseModel):
    description: str

    example: str

    name: str


class DataRoot(BaseModel):
    description: str

    name: str

    shape: Optional[List[DataRootShape]] = None
    """Known root members; meta lists all execution calendar variables"""


class DataStepReference(BaseModel):
    note: str

    pattern: str

    key_rule: Optional[str] = FieldInfo(alias="keyRule", default=None)

    slug_rule: Optional[str] = FieldInfo(alias="slugRule", default=None)


class Data(BaseModel):
    grammar: str

    loop: DataLoop

    payload_aliases: List[str] = FieldInfo(alias="payloadAliases")

    roots: List[DataRoot]

    step_reference: DataStepReference = FieldInfo(alias="stepReference")

    template_resolution_version: int = FieldInfo(alias="templateResolutionVersion")


class RoutineTemplateContextResponse(BaseModel):
    data: Data
