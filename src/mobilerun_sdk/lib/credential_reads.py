"""Async credential metadata and foreground-app field reads."""

from __future__ import annotations

from uuid import UUID
from typing import Any, AsyncIterator, cast

from ..sdk import AsyncCredential
from .._utils import is_list
from .._client import AsyncMobilerun
from ..sdk._common import next_object_page
from ..types.credential_list_response import Item
from ..types.credential_retrieve_response import Data as Detail
from ..types.credentials.package_list_response import Data, DataField

__all__ = ["list_credentials", "get_credential", "read_credential_field"]


def _metadata(client: AsyncMobilerun, row: Item | Detail | Data) -> AsyncCredential:
    # Construct a fresh snapshot. A server may return values or extra fields even on metadata reads.
    if (
        not isinstance(cast(object, row.id), str)
        or not isinstance(cast(object, row.package_name), str)
        or not row.package_name
        or not isinstance(cast(object, row.credential_name), str)
        or not row.credential_name
        or any(
            value is not None and not isinstance(cast(object, value), str)
            for value in (row.source, row.label, row.owner_id, row.created_by, row.user_id, row.secret_path)
        )
        or not is_list(cast(object, row.fields))
        or any(not isinstance(getattr(item, "field_type", None), str) for item in row.fields)
    ):
        raise ValueError("invalid credential metadata")
    info = Data.construct(
        id=str(UUID(row.id)),
        packageName=row.package_name,
        credentialName=row.credential_name,
        source=row.source,
        label=row.label,
        ownerId=row.owner_id,
        createdBy=row.created_by,
        userId=row.user_id,
        secretPath=row.secret_path,
        fields=[DataField.construct(fieldType=item.field_type) for item in row.fields],
    )
    return AsyncCredential(client, info.package_name, info.credential_name, info, info_root="")


async def list_credentials(
    client: AsyncMobilerun, *, package_name: str | None = None
) -> AsyncIterator[AsyncCredential]:
    """Yield metadata from one package or every page across packages."""
    if package_name is not None:
        package = await client.credentials.packages.list(package_name, extra_query={"values": "false"})
        for row in package.data:
            # The package list echoes the requested spelling, unlike the UUID field route.
            if row.package_name != package_name:
                raise ValueError("unexpected credential package")
            yield _metadata(client, row)
        return
    page: int | None = 1
    while page is not None:
        response = await client.credentials.list(page=page, extra_query={"values": "false"})
        for item in response.items:
            yield _metadata(client, item)
        p = response.pagination
        page = next_object_page(p.page, p.has_next, p.pages, page)


async def get_credential(client: AsyncMobilerun, id: str) -> AsyncCredential:
    """Fetch metadata by owner UUID. The handle's id remains the package-local credential name."""
    canonical = str(UUID(id))
    row = (await client.credentials.retrieve(canonical)).data
    if str(row.id).lower() != canonical:
        raise ValueError("unexpected credential id")
    return _metadata(client, row)


async def read_credential_field(credential: AsyncCredential, field: str, app: str) -> str:
    """Fetch exactly one fresh value for the foreground app. HTTP errors propagate to the caller."""
    if not isinstance(credential.info, Data) or not app:
        raise ValueError("credential metadata and app required")
    canonical = str(UUID(credential.info.id))
    # Each attempt is audited. Only the owner can match the foreground app to its stored package.
    client = credential.api.with_options(max_retries=0)
    response = await client.credentials.retrieve_field(cast(Any, field), credential_id=canonical, app=app)
    row = response.data
    if str(row.id).lower() != canonical or not is_list(cast(object, row.fields)) or len(row.fields) != 1:
        raise ValueError("unexpected credential field")
    item = row.fields[0]
    if getattr(item, "field_type", None) != field or not isinstance(cast(object, item.value), str) or not item.value:
        raise ValueError("unexpected credential field")
    return item.value
