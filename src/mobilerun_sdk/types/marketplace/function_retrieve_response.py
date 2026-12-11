# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Dict, List, Optional
from datetime import datetime
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from ..._models import BaseModel

__all__ = [
    "FunctionRetrieveResponse",
    "Data",
    "DataPublisher",
    "DataVersion",
    "DataVersionConsent",
    "DataVersionConsentMissing",
    "DataVersionConsentMissingConsumerDataRead",
    "DataVersionConsentMissingPermission",
    "DataVersionRequires",
]


class DataPublisher(BaseModel):
    badge: Optional[Literal["official", "verified"]] = None

    description: Optional[str] = None

    name: str

    support_contact: Optional[str] = FieldInfo(alias="supportContact", default=None)

    website_url: Optional[str] = FieldInfo(alias="websiteUrl", default=None)


class DataVersionConsentMissingConsumerDataRead(BaseModel):
    action: Literal["read"]

    resource: Literal["mailbox", "phone_number", "proxy", "device_profile"]


class DataVersionConsentMissingPermission(BaseModel):
    action: str

    resource: str


class DataVersionConsentMissing(BaseModel):
    consumer_data_reads: List[DataVersionConsentMissingConsumerDataRead] = FieldInfo(alias="consumerDataReads")

    dataset_key: bool = FieldInfo(alias="datasetKey")

    hosts: List[str]

    output_kind: bool = FieldInfo(alias="outputKind")

    permissions: List[DataVersionConsentMissingPermission]

    publisher_org_id: bool = FieldInfo(alias="publisherOrgId")

    requires: List[Literal["device", "mailbox", "proxy", "tasks", "ai"]]


class DataVersionConsent(BaseModel):
    """Whether the caller's organisation has consented to what this version asks for."""

    covered: bool

    missing: DataVersionConsentMissing


class DataVersionRequires(BaseModel):
    ai: bool
    """Platform AI usage of a run is billed to the organisation that starts it."""

    device: bool

    mailbox: bool

    proxy: bool

    tasks: bool


class DataVersion(BaseModel):
    api_key_permissions: Dict[str, List[str]] = FieldInfo(alias="apiKeyPermissions")

    approved_at: datetime = FieldInfo(alias="approvedAt")

    consent: DataVersionConsent
    """Whether the caller's organisation has consented to what this version asks for."""

    dataset_key: Optional[str] = FieldInfo(alias="datasetKey", default=None)

    function_id: str = FieldInfo(alias="functionId")

    hosts: List[str]

    input_schema: Optional[Dict[str, object]] = FieldInfo(alias="inputSchema", default=None)

    output_kind: Optional[str] = FieldInfo(alias="outputKind", default=None)

    output_schema: Optional[Dict[str, object]] = FieldInfo(alias="outputSchema", default=None)

    requires: DataVersionRequires

    requires_device: bool = FieldInfo(alias="requiresDevice")

    version: int


class Data(BaseModel):
    access: Literal["public", "granted"]

    category: str

    description: str

    icon: str

    installed: bool
    """The caller's organisation has an installation for this listing."""

    publisher: DataPublisher

    slug: str

    success_fee_minutes: Optional[float] = FieldInfo(alias="successFeeMinutes", default=None)
    """Extra function minutes charged once per succeeded run; null = no fee."""

    summary: str

    title: str

    version: DataVersion


class FunctionRetrieveResponse(BaseModel):
    data: Data
