# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Dict, List, Union, Optional
from datetime import datetime
from typing_extensions import Literal, TypeAlias

from pydantic import Field as FieldInfo

from ...._models import BaseModel

__all__ = [
    "FunctionValidation",
    "Error",
    "ErrorRepair",
    "Warning",
    "WarningRepair",
    "Requires",
    "RequiresSlot",
    "RequiresSlotUnionMember0",
    "RequiresSlotUnionMember1",
    "RequiresSlotUnionMember2",
    "RequiresSlotUnionMember3",
]


class ErrorRepair(BaseModel):
    action: str

    hint: str


class Error(BaseModel):
    code: str

    message: str

    line: Optional[int] = None

    repair: Optional[ErrorRepair] = None


class WarningRepair(BaseModel):
    action: str

    hint: str


class Warning(BaseModel):
    code: str

    message: str

    line: Optional[int] = None

    repair: Optional[WarningRepair] = None


class RequiresSlotUnionMember0(BaseModel):
    kind: Literal["mailbox"]

    many: bool

    name: str


class RequiresSlotUnionMember1(BaseModel):
    kind: Literal["mailboxes"]

    many: Literal[False]

    name: str


class RequiresSlotUnionMember2(BaseModel):
    kind: Literal["credential"]

    many: bool

    name: str

    package: str


class RequiresSlotUnionMember3(BaseModel):
    kind: Literal["credentials"]

    many: Literal[False]

    name: str

    package: str


RequiresSlot: TypeAlias = Union[
    RequiresSlotUnionMember0, RequiresSlotUnionMember1, RequiresSlotUnionMember2, RequiresSlotUnionMember3
]


class Requires(BaseModel):
    """What the function declares it needs; null for an older runtime."""

    credentials: List[str]
    """Package names of the vault credentials the function reads, sorted and unique."""

    device: bool
    """The function needs a device; a run without one is refused."""

    mailbox: bool
    """The function uses a mailbox."""

    proxy: bool
    """The function uses a proxy."""

    tasks: bool
    """The function starts tasks."""

    ai: Optional[bool] = None
    """The function calls the platform AI; usage is billed to the run organization."""

    mailbox_label: Optional[str] = FieldInfo(alias="mailboxLabel", default=None)
    """
    Label of the mailbox the function binds with binding(label=...); absent when it
    takes the owner's only mailbox or uses none.
    """

    slots: Optional[List[RequiresSlot]] = None


class FunctionValidation(BaseModel):
    id: str

    created_at: datetime = FieldInfo(alias="createdAt")

    errors: List[Error]

    status: Literal["pending", "done", "failed"]

    warnings: List[Warning]

    dataset_key: Optional[str] = FieldInfo(alias="datasetKey", default=None)

    finished_at: Optional[datetime] = FieldInfo(alias="finishedAt", default=None)

    input_schema: Optional[Dict[str, object]] = FieldInfo(alias="inputSchema", default=None)

    output_kind: Optional[Literal["value", "dataset", "none"]] = FieldInfo(alias="outputKind", default=None)

    output_schema: Optional[Dict[str, object]] = FieldInfo(alias="outputSchema", default=None)

    requires: Optional[Requires] = None
    """What the function declares it needs; null for an older runtime."""

    runtime_version: Optional[str] = FieldInfo(alias="runtimeVersion", default=None)

    valid: Optional[bool] = None
