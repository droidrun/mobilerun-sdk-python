from __future__ import annotations

from typing import Any

import httpx
import pytest

from mobilerun_sdk import APIStatusError, AsyncMobilerun
from mobilerun_sdk.sdk import AsyncCredential, AsyncCredentialManager
from mobilerun_sdk.lib.credential_reads import get_credential, list_credentials, read_credential_field
from mobilerun_sdk.types.credentials.package_list_response import Data

ID = "bbbbbbbb-1111-4111-8111-111111111111"
OTHER = "aaaaaaaa-2222-4222-8222-222222222222"
APP = "com.example"
METADATA_ROW = {
    "id": ID,
    "credentialName": "work",
    "packageName": APP,
    "ownerId": OTHER,
    "secretPath": "fixture",
    "source": "mobilerun",
    "fields": [{"fieldType": "password"}],
}
ROW = {
    **METADATA_ROW,
    "fields": [{"fieldType": "password", "value": "synthetic", "extra": "synthetic"}],
    "value": "synthetic",
}


def client_for(*responses: Any) -> tuple[AsyncMobilerun, list[tuple[str, dict[str, str]]]]:
    requests: list[tuple[str, dict[str, str]]] = []
    script = iter(responses)

    def serve(request: httpx.Request) -> httpx.Response:
        assert request.method == "GET"
        requests.append((request.url.path, dict(request.url.params)))
        data = next(script)
        if isinstance(data, int):
            return httpx.Response(data, json={"message": "refused"})
        return httpx.Response(200, json=data)

    return AsyncMobilerun(
        api_key="test",
        base_url="https://example.invalid/v1",
        http_client=httpx.AsyncClient(transport=httpx.MockTransport(serve)),
    ), requests


@pytest.mark.parametrize("row", [METADATA_ROW, ROW], ids=["metadata-only", "unexpected-values"])
async def test_metadata(row: dict[str, Any]) -> None:
    client, requests = client_for(
        {
            "items": [row],
            "pagination": {"page": 1, "pages": 2, "hasNext": True, "hasPrev": False, "pageSize": 1, "total": 2},
        },
        {
            "items": [dict(row, id=OTHER)],
            "pagination": {"page": 2, "pages": 2, "hasNext": False, "hasPrev": True, "pageSize": 1, "total": 2},
        },
        {"data": [row]},
        {"data": row},
    )
    async with client:
        rows = [item async for item in list_credentials(client)]
        rows.extend([item async for item in list_credentials(client, package_name=APP)])
        rows.append(await get_credential(client, ID.upper()))
    assert requests == [
        ("/v1/credentials", {"page": "1", "values": "false"}),
        ("/v1/credentials", {"page": "2", "values": "false"}),
        (f"/v1/credentials/packages/{APP}", {"values": "false"}),
        (f"/v1/credentials/{ID}", {}),
    ]
    assert len(rows) == 4
    for handle, expected in zip(rows, (ID, OTHER, ID, ID), strict=True):
        assert type(handle) is AsyncCredential and isinstance(handle.info, Data)
        assert (handle.id, handle.package_name, handle.info.id, handle.source) == ("work", APP, expected, "mobilerun")
        assert [f.field_type for f in handle.info.fields] == ["password"]
        assert [f.value for f in handle.info.fields] == [None]
        assert "synthetic" not in repr(handle.info) + handle.info.model_dump_json()


async def test_existing_package_manager() -> None:
    client, requests = client_for({"data": [ROW]})
    async with client:
        (handle,) = [item async for item in AsyncCredentialManager(client, APP).list()]
    assert requests == [(f"/v1/credentials/packages/{APP}", {})]
    assert isinstance(handle.info, Data) and handle.info.fields[0].value == "synthetic"


async def test_metadata_mismatch() -> None:
    client, requests = client_for({"data": ROW}, {"data": [ROW]})
    async with client:
        with pytest.raises(ValueError, match="unexpected credential id"):
            await get_credential(client, OTHER)
        with pytest.raises(ValueError, match="unexpected credential package"):
            await anext(list_credentials(client, package_name="other"))
    assert len(requests) == 2


async def test_owner_decides_app() -> None:
    client, requests = client_for({"data": [ROW]}, {"data": dict(ROW, packageName="com-example")})
    async with client:
        (handle,) = [item async for item in list_credentials(client, package_name=APP)]
        assert await read_credential_field(handle, "password", APP) == "synthetic"
    assert requests == [
        (f"/v1/credentials/packages/{APP}", {"values": "false"}),
        (f"/v1/credentials/{ID}/fields/password", {"app": APP}),
    ]


@pytest.mark.parametrize("status", [409, 500])
async def test_value_read_never_retries(status: int) -> None:
    client, requests = client_for({"data": ROW}, status, status, status)
    async with client:
        retries = client.max_retries
        assert retries > 0
        handle = await get_credential(client, ID)
        with pytest.raises(APIStatusError) as error:
            await read_credential_field(handle, "password", APP)
        assert error.value.status_code == status
        assert client.max_retries == retries
    assert requests[1:] == [(f"/v1/credentials/{ID}/fields/password", {"app": APP})]


@pytest.mark.parametrize("key", ["source", "label", "ownerId", "createdBy", "userId", "secretPath"])
async def test_reject_nested_metadata(key: str) -> None:
    client, _ = client_for({"data": {**ROW, key: {"value": "synthetic"}}})
    async with client:
        with pytest.raises(ValueError, match="^invalid credential metadata$"):
            await get_credential(client, ID)


async def test_canonical_owner_id() -> None:
    client, _ = client_for({"data": dict(ROW, id=ID.upper())}, {"data": [dict(ROW, id=ID.replace("-", ""))]})
    async with client:
        detail = await get_credential(client, ID)
        (listed,) = [item async for item in list_credentials(client, package_name=APP)]
    for handle in (detail, listed):
        assert isinstance(handle.info, Data) and handle.info.id == ID


@pytest.mark.parametrize("changes", [{"packageName": ""}, {"fields": [{"fieldType": 7}]}])
async def test_invalid_metadata(changes: dict[str, Any]) -> None:
    client, requests = client_for({"data": {**ROW, **changes}})
    async with client:
        with pytest.raises(ValueError, match="^invalid credential metadata$"):
            await get_credential(client, ID)
    assert len(requests) == 1


async def test_missing_pagination_flag() -> None:
    client, requests = client_for(
        {"items": [], "pagination": {"page": 1, "pages": 1, "hasPrev": False, "pageSize": 1, "total": 0}}
    )
    async with client:
        with pytest.raises(ValueError, match="^Invalid object pagination metadata$"):
            await anext(list_credentials(client))
    assert requests == [("/v1/credentials", {"page": "1", "values": "false"})]


async def test_repeated_page() -> None:
    response: dict[str, object] = {
        "items": [],
        "pagination": {"page": 1, "pages": 3, "hasNext": True, "hasPrev": False, "pageSize": 1, "total": 3},
    }
    client, requests = client_for(response, response)
    async with client:
        with pytest.raises(ValueError, match="^Object pagination made no forward progress$"):
            await anext(list_credentials(client))
    assert requests == [
        ("/v1/credentials", {"page": "1", "values": "false"}),
        ("/v1/credentials", {"page": "2", "values": "false"}),
    ]


@pytest.mark.parametrize("app,valid_info", [("", True), (APP, False)])
async def test_field_requires_app_and_metadata(app: str, valid_info: bool) -> None:
    client, requests = client_for({"data": ROW})
    async with client:
        handle = await get_credential(client, ID)
        if not valid_info:
            handle.info = None
        with pytest.raises(ValueError, match="^credential metadata and app required$"):
            await read_credential_field(handle, "password", app)
    assert requests == [(f"/v1/credentials/{ID}", {})]


async def test_field() -> None:
    client, requests = client_for({"data": ROW}, {"data": ROW}, 409, 404)
    async with client:
        handle = await get_credential(client, ID)
        assert await read_credential_field(handle, "password", APP) == "synthetic"
        for status in (409, 404):
            with pytest.raises(APIStatusError) as error:
                await read_credential_field(handle, "password", APP)
            assert error.value.status_code == status
    assert requests[1:] == [(f"/v1/credentials/{ID}/fields/password", {"app": APP})] * 3
    assert "synthetic" not in repr(handle.info)


@pytest.mark.parametrize(
    "changes",
    [
        {"id": OTHER},
        {"fields": [None]},
        {"fields": []},
        {"fields": [{"fieldType": "password"}]},
        {"fields": [{"fieldType": "username", "value": "synthetic"}]},
        {"fields": [{"fieldType": "password", "value": "synthetic"}] * 2},
        {"fields": [{"fieldType": "password", "value": ""}]},
    ],
)
async def test_wrong_field(changes: dict[str, Any]) -> None:
    client, requests = client_for({"data": ROW}, {"data": {**ROW, **changes}})
    async with client:
        handle = await get_credential(client, ID)
        with pytest.raises(ValueError, match="^unexpected credential field$"):
            await read_credential_field(handle, "password", APP)
    assert len(requests) == 2
