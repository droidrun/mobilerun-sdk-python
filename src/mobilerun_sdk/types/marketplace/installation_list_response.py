# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from datetime import datetime
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from ..._models import BaseModel

__all__ = [
    "InstallationListResponse",
    "Data",
    "DataItem",
    "DataItemVersion",
    "DataItemVersionContract",
    "DataItemVersionContractAcknowledged",
    "DataItemVersionContractPermission",
]


class DataItemVersionContractAcknowledged(BaseModel):
    action: Literal["read"]

    resource: Literal["mailbox", "phone_number", "proxy", "device_profile"]


class DataItemVersionContractPermission(BaseModel):
    action: str

    resource: str


class DataItemVersionContract(BaseModel):
    acknowledged: List[DataItemVersionContractAcknowledged]

    acknowledged_for: Optional[str] = FieldInfo(alias="acknowledgedFor", default=None)

    dataset_key: Optional[str] = FieldInfo(alias="datasetKey", default=None)

    hosts: List[str]

    output_kind: Optional[str] = FieldInfo(alias="outputKind", default=None)

    permissions: List[DataItemVersionContractPermission]

    publisher_org_id: str = FieldInfo(alias="publisherOrgId")

    requires: List[Literal["device", "mailbox", "proxy", "tasks", "ai"]]


class DataItemVersion(BaseModel):
    consented_at: datetime = FieldInfo(alias="consentedAt")

    consented_by: str = FieldInfo(alias="consentedBy")

    contract: DataItemVersionContract

    script_id: str = FieldInfo(alias="scriptId")

    updated_at: datetime = FieldInfo(alias="updatedAt")


class DataItem(BaseModel):
    id: str

    consented_at: datetime = FieldInfo(alias="consentedAt")

    consented_by: str = FieldInfo(alias="consentedBy")

    listing_id: str = FieldInfo(alias="listingId")

    org_id: str = FieldInfo(alias="orgId")

    slug: str

    updated_at: datetime = FieldInfo(alias="updatedAt")

    versions: List[DataItemVersion]


class Data(BaseModel):
    items: List[DataItem]


class InstallationListResponse(BaseModel):
    data: Data
