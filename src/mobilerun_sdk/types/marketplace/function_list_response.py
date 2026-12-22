# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Dict, List, Optional
from datetime import datetime
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from ..._models import BaseModel
from ..shared.pagination import Pagination

__all__ = [
    "FunctionListResponse",
    "Data",
    "DataItem",
    "DataItemPublisher",
    "DataItemVersion",
    "DataItemVersionRequires",
]


class DataItemPublisher(BaseModel):
    badge: Optional[Literal["official", "verified"]] = None

    description: Optional[str] = None

    name: str

    support_contact: Optional[str] = FieldInfo(alias="supportContact", default=None)

    website_url: Optional[str] = FieldInfo(alias="websiteUrl", default=None)


class DataItemVersionRequires(BaseModel):
    ai: bool
    """Platform AI usage of a run is billed to the organisation that starts it."""

    device: bool

    mailbox: bool

    proxy: bool

    tasks: bool


class DataItemVersion(BaseModel):
    api_key_permissions: Dict[str, List[str]] = FieldInfo(alias="apiKeyPermissions")

    approved_at: datetime = FieldInfo(alias="approvedAt")

    dataset_key: Optional[str] = FieldInfo(alias="datasetKey", default=None)

    function_id: str = FieldInfo(alias="functionId")

    hosts: List[str]

    input_schema: Optional[Dict[str, object]] = FieldInfo(alias="inputSchema", default=None)

    output_kind: Optional[str] = FieldInfo(alias="outputKind", default=None)

    output_schema: Optional[Dict[str, object]] = FieldInfo(alias="outputSchema", default=None)

    requires: DataItemVersionRequires

    requires_device: bool = FieldInfo(alias="requiresDevice")

    version: int


class DataItem(BaseModel):
    access: Literal["public", "granted"]

    category: str

    description: str

    icon: str

    installed: bool
    """The caller's organisation has an installation for this listing."""

    publisher: DataItemPublisher

    slug: str

    success_fee_minutes: Optional[float] = FieldInfo(alias="successFeeMinutes", default=None)
    """Extra function minutes charged once per succeeded run; null = no fee."""

    summary: str

    title: str

    version: DataItemVersion


class Data(BaseModel):
    items: List[DataItem]

    pagination: Pagination


class FunctionListResponse(BaseModel):
    data: Data
