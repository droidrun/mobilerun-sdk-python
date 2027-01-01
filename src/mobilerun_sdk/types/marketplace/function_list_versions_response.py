# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Dict, List, Optional
from datetime import datetime
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from ..._models import BaseModel

__all__ = [
    "FunctionListVersionsResponse",
    "Data",
    "DataItem",
    "DataItemConsent",
    "DataItemConsentMissing",
    "DataItemConsentMissingConsumerDataRead",
    "DataItemConsentMissingPermission",
    "DataItemRequires",
]


class DataItemConsentMissingConsumerDataRead(BaseModel):
    action: Literal["read"]

    resource: Literal["mailbox", "phone_number", "proxy", "device_profile"]


class DataItemConsentMissingPermission(BaseModel):
    action: str

    resource: str


class DataItemConsentMissing(BaseModel):
    consumer_data_reads: List[DataItemConsentMissingConsumerDataRead] = FieldInfo(alias="consumerDataReads")

    dataset_key: bool = FieldInfo(alias="datasetKey")

    hosts: List[str]

    output_kind: bool = FieldInfo(alias="outputKind")

    permissions: List[DataItemConsentMissingPermission]

    publisher_org_id: bool = FieldInfo(alias="publisherOrgId")

    requires: List[Literal["device", "mailbox", "proxy", "tasks", "ai"]]


class DataItemConsent(BaseModel):
    """Whether the caller's organisation has consented to what this version asks for."""

    covered: bool

    missing: DataItemConsentMissing


class DataItemRequires(BaseModel):
    ai: bool
    """Platform AI usage of a run is billed to the organisation that starts it."""

    device: bool

    mailbox: bool

    proxy: bool

    tasks: bool


class DataItem(BaseModel):
    api_key_permissions: Dict[str, List[str]] = FieldInfo(alias="apiKeyPermissions")

    approved_at: datetime = FieldInfo(alias="approvedAt")

    consent: DataItemConsent
    """Whether the caller's organisation has consented to what this version asks for."""

    dataset_key: Optional[str] = FieldInfo(alias="datasetKey", default=None)

    function_id: str = FieldInfo(alias="functionId")

    hosts: List[str]

    input_schema: Optional[Dict[str, object]] = FieldInfo(alias="inputSchema", default=None)

    output_kind: Optional[str] = FieldInfo(alias="outputKind", default=None)

    output_schema: Optional[Dict[str, object]] = FieldInfo(alias="outputSchema", default=None)

    requires: DataItemRequires

    requires_device: bool = FieldInfo(alias="requiresDevice")

    version: int


class Data(BaseModel):
    items: List[DataItem]


class FunctionListVersionsResponse(BaseModel):
    data: Data
