# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from tests.utils import assert_matches_type
from mobilerun_sdk import Mobilerun, AsyncMobilerun
from mobilerun_sdk.types.devices import ElementFindResult

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestElements:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_find(self, client: Mobilerun) -> None:
        element = client.devices.elements.find(
            device_id="deviceId",
        )
        assert_matches_type(ElementFindResult, element, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_find_with_all_params(self, client: Mobilerun) -> None:
        element = client.devices.elements.find(
            device_id="deviceId",
            id="x",
            any_contains="x",
            description="x",
            description_contains="x",
            index=0,
            limit=1,
            on_screen=True,
            text="x",
            text_contains="x",
            wait_ms=0,
            x_device_display_id=0,
        )
        assert_matches_type(ElementFindResult, element, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_find(self, client: Mobilerun) -> None:
        response = client.devices.elements.with_raw_response.find(
            device_id="deviceId",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        element = response.parse()
        assert_matches_type(ElementFindResult, element, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_find(self, client: Mobilerun) -> None:
        with client.devices.elements.with_streaming_response.find(
            device_id="deviceId",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            element = response.parse()
            assert_matches_type(ElementFindResult, element, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_find(self, client: Mobilerun) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `device_id` but received ''"):
            client.devices.elements.with_raw_response.find(
                device_id="",
            )


class TestAsyncElements:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_find(self, async_client: AsyncMobilerun) -> None:
        element = await async_client.devices.elements.find(
            device_id="deviceId",
        )
        assert_matches_type(ElementFindResult, element, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_find_with_all_params(self, async_client: AsyncMobilerun) -> None:
        element = await async_client.devices.elements.find(
            device_id="deviceId",
            id="x",
            any_contains="x",
            description="x",
            description_contains="x",
            index=0,
            limit=1,
            on_screen=True,
            text="x",
            text_contains="x",
            wait_ms=0,
            x_device_display_id=0,
        )
        assert_matches_type(ElementFindResult, element, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_find(self, async_client: AsyncMobilerun) -> None:
        response = await async_client.devices.elements.with_raw_response.find(
            device_id="deviceId",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        element = await response.parse()
        assert_matches_type(ElementFindResult, element, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_find(self, async_client: AsyncMobilerun) -> None:
        async with async_client.devices.elements.with_streaming_response.find(
            device_id="deviceId",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            element = await response.parse()
            assert_matches_type(ElementFindResult, element, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_find(self, async_client: AsyncMobilerun) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `device_id` but received ''"):
            await async_client.devices.elements.with_raw_response.find(
                device_id="",
            )
