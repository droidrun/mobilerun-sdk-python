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
    def test_method_find_overload_1(self, client: Mobilerun) -> None:
        element = client.devices.elements.find(
            device_id="deviceId",
            text="x",
        )
        assert_matches_type(ElementFindResult, element, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_find_with_all_params_overload_1(self, client: Mobilerun) -> None:
        element = client.devices.elements.find(
            device_id="deviceId",
            text="x",
            id="x",
            any_contains="x",
            description="x",
            description_contains="x",
            index=0,
            limit=1,
            on_screen=True,
            text_contains="x",
            wait_ms=0,
            x_device_display_id=0,
        )
        assert_matches_type(ElementFindResult, element, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_find_overload_1(self, client: Mobilerun) -> None:
        response = client.devices.elements.with_raw_response.find(
            device_id="deviceId",
            text="x",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        element = response.parse()
        assert_matches_type(ElementFindResult, element, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_find_overload_1(self, client: Mobilerun) -> None:
        with client.devices.elements.with_streaming_response.find(
            device_id="deviceId",
            text="x",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            element = response.parse()
            assert_matches_type(ElementFindResult, element, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_find_overload_1(self, client: Mobilerun) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `device_id` but received ''"):
            client.devices.elements.with_raw_response.find(
                device_id="",
                text="x",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_find_overload_2(self, client: Mobilerun) -> None:
        element = client.devices.elements.find(
            device_id="deviceId",
            id="x",
        )
        assert_matches_type(ElementFindResult, element, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_find_with_all_params_overload_2(self, client: Mobilerun) -> None:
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
    def test_raw_response_find_overload_2(self, client: Mobilerun) -> None:
        response = client.devices.elements.with_raw_response.find(
            device_id="deviceId",
            id="x",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        element = response.parse()
        assert_matches_type(ElementFindResult, element, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_find_overload_2(self, client: Mobilerun) -> None:
        with client.devices.elements.with_streaming_response.find(
            device_id="deviceId",
            id="x",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            element = response.parse()
            assert_matches_type(ElementFindResult, element, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_find_overload_2(self, client: Mobilerun) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `device_id` but received ''"):
            client.devices.elements.with_raw_response.find(
                device_id="",
                id="x",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_find_overload_3(self, client: Mobilerun) -> None:
        element = client.devices.elements.find(
            device_id="deviceId",
            description="x",
        )
        assert_matches_type(ElementFindResult, element, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_find_with_all_params_overload_3(self, client: Mobilerun) -> None:
        element = client.devices.elements.find(
            device_id="deviceId",
            description="x",
            id="x",
            any_contains="x",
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
    def test_raw_response_find_overload_3(self, client: Mobilerun) -> None:
        response = client.devices.elements.with_raw_response.find(
            device_id="deviceId",
            description="x",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        element = response.parse()
        assert_matches_type(ElementFindResult, element, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_find_overload_3(self, client: Mobilerun) -> None:
        with client.devices.elements.with_streaming_response.find(
            device_id="deviceId",
            description="x",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            element = response.parse()
            assert_matches_type(ElementFindResult, element, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_find_overload_3(self, client: Mobilerun) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `device_id` but received ''"):
            client.devices.elements.with_raw_response.find(
                device_id="",
                description="x",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_find_overload_4(self, client: Mobilerun) -> None:
        element = client.devices.elements.find(
            device_id="deviceId",
            text_contains="x",
        )
        assert_matches_type(ElementFindResult, element, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_find_with_all_params_overload_4(self, client: Mobilerun) -> None:
        element = client.devices.elements.find(
            device_id="deviceId",
            text_contains="x",
            id="x",
            any_contains="x",
            description="x",
            description_contains="x",
            index=0,
            limit=1,
            on_screen=True,
            text="x",
            wait_ms=0,
            x_device_display_id=0,
        )
        assert_matches_type(ElementFindResult, element, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_find_overload_4(self, client: Mobilerun) -> None:
        response = client.devices.elements.with_raw_response.find(
            device_id="deviceId",
            text_contains="x",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        element = response.parse()
        assert_matches_type(ElementFindResult, element, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_find_overload_4(self, client: Mobilerun) -> None:
        with client.devices.elements.with_streaming_response.find(
            device_id="deviceId",
            text_contains="x",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            element = response.parse()
            assert_matches_type(ElementFindResult, element, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_find_overload_4(self, client: Mobilerun) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `device_id` but received ''"):
            client.devices.elements.with_raw_response.find(
                device_id="",
                text_contains="x",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_find_overload_5(self, client: Mobilerun) -> None:
        element = client.devices.elements.find(
            device_id="deviceId",
            description_contains="x",
        )
        assert_matches_type(ElementFindResult, element, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_find_with_all_params_overload_5(self, client: Mobilerun) -> None:
        element = client.devices.elements.find(
            device_id="deviceId",
            description_contains="x",
            id="x",
            any_contains="x",
            description="x",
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
    def test_raw_response_find_overload_5(self, client: Mobilerun) -> None:
        response = client.devices.elements.with_raw_response.find(
            device_id="deviceId",
            description_contains="x",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        element = response.parse()
        assert_matches_type(ElementFindResult, element, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_find_overload_5(self, client: Mobilerun) -> None:
        with client.devices.elements.with_streaming_response.find(
            device_id="deviceId",
            description_contains="x",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            element = response.parse()
            assert_matches_type(ElementFindResult, element, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_find_overload_5(self, client: Mobilerun) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `device_id` but received ''"):
            client.devices.elements.with_raw_response.find(
                device_id="",
                description_contains="x",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_find_overload_6(self, client: Mobilerun) -> None:
        element = client.devices.elements.find(
            device_id="deviceId",
            any_contains="x",
        )
        assert_matches_type(ElementFindResult, element, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_find_with_all_params_overload_6(self, client: Mobilerun) -> None:
        element = client.devices.elements.find(
            device_id="deviceId",
            any_contains="x",
            id="x",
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
    def test_raw_response_find_overload_6(self, client: Mobilerun) -> None:
        response = client.devices.elements.with_raw_response.find(
            device_id="deviceId",
            any_contains="x",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        element = response.parse()
        assert_matches_type(ElementFindResult, element, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_find_overload_6(self, client: Mobilerun) -> None:
        with client.devices.elements.with_streaming_response.find(
            device_id="deviceId",
            any_contains="x",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            element = response.parse()
            assert_matches_type(ElementFindResult, element, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_find_overload_6(self, client: Mobilerun) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `device_id` but received ''"):
            client.devices.elements.with_raw_response.find(
                device_id="",
                any_contains="x",
            )


class TestAsyncElements:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_find_overload_1(self, async_client: AsyncMobilerun) -> None:
        element = await async_client.devices.elements.find(
            device_id="deviceId",
            text="x",
        )
        assert_matches_type(ElementFindResult, element, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_find_with_all_params_overload_1(self, async_client: AsyncMobilerun) -> None:
        element = await async_client.devices.elements.find(
            device_id="deviceId",
            text="x",
            id="x",
            any_contains="x",
            description="x",
            description_contains="x",
            index=0,
            limit=1,
            on_screen=True,
            text_contains="x",
            wait_ms=0,
            x_device_display_id=0,
        )
        assert_matches_type(ElementFindResult, element, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_find_overload_1(self, async_client: AsyncMobilerun) -> None:
        response = await async_client.devices.elements.with_raw_response.find(
            device_id="deviceId",
            text="x",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        element = await response.parse()
        assert_matches_type(ElementFindResult, element, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_find_overload_1(self, async_client: AsyncMobilerun) -> None:
        async with async_client.devices.elements.with_streaming_response.find(
            device_id="deviceId",
            text="x",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            element = await response.parse()
            assert_matches_type(ElementFindResult, element, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_find_overload_1(self, async_client: AsyncMobilerun) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `device_id` but received ''"):
            await async_client.devices.elements.with_raw_response.find(
                device_id="",
                text="x",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_find_overload_2(self, async_client: AsyncMobilerun) -> None:
        element = await async_client.devices.elements.find(
            device_id="deviceId",
            id="x",
        )
        assert_matches_type(ElementFindResult, element, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_find_with_all_params_overload_2(self, async_client: AsyncMobilerun) -> None:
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
    async def test_raw_response_find_overload_2(self, async_client: AsyncMobilerun) -> None:
        response = await async_client.devices.elements.with_raw_response.find(
            device_id="deviceId",
            id="x",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        element = await response.parse()
        assert_matches_type(ElementFindResult, element, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_find_overload_2(self, async_client: AsyncMobilerun) -> None:
        async with async_client.devices.elements.with_streaming_response.find(
            device_id="deviceId",
            id="x",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            element = await response.parse()
            assert_matches_type(ElementFindResult, element, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_find_overload_2(self, async_client: AsyncMobilerun) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `device_id` but received ''"):
            await async_client.devices.elements.with_raw_response.find(
                device_id="",
                id="x",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_find_overload_3(self, async_client: AsyncMobilerun) -> None:
        element = await async_client.devices.elements.find(
            device_id="deviceId",
            description="x",
        )
        assert_matches_type(ElementFindResult, element, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_find_with_all_params_overload_3(self, async_client: AsyncMobilerun) -> None:
        element = await async_client.devices.elements.find(
            device_id="deviceId",
            description="x",
            id="x",
            any_contains="x",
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
    async def test_raw_response_find_overload_3(self, async_client: AsyncMobilerun) -> None:
        response = await async_client.devices.elements.with_raw_response.find(
            device_id="deviceId",
            description="x",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        element = await response.parse()
        assert_matches_type(ElementFindResult, element, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_find_overload_3(self, async_client: AsyncMobilerun) -> None:
        async with async_client.devices.elements.with_streaming_response.find(
            device_id="deviceId",
            description="x",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            element = await response.parse()
            assert_matches_type(ElementFindResult, element, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_find_overload_3(self, async_client: AsyncMobilerun) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `device_id` but received ''"):
            await async_client.devices.elements.with_raw_response.find(
                device_id="",
                description="x",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_find_overload_4(self, async_client: AsyncMobilerun) -> None:
        element = await async_client.devices.elements.find(
            device_id="deviceId",
            text_contains="x",
        )
        assert_matches_type(ElementFindResult, element, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_find_with_all_params_overload_4(self, async_client: AsyncMobilerun) -> None:
        element = await async_client.devices.elements.find(
            device_id="deviceId",
            text_contains="x",
            id="x",
            any_contains="x",
            description="x",
            description_contains="x",
            index=0,
            limit=1,
            on_screen=True,
            text="x",
            wait_ms=0,
            x_device_display_id=0,
        )
        assert_matches_type(ElementFindResult, element, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_find_overload_4(self, async_client: AsyncMobilerun) -> None:
        response = await async_client.devices.elements.with_raw_response.find(
            device_id="deviceId",
            text_contains="x",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        element = await response.parse()
        assert_matches_type(ElementFindResult, element, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_find_overload_4(self, async_client: AsyncMobilerun) -> None:
        async with async_client.devices.elements.with_streaming_response.find(
            device_id="deviceId",
            text_contains="x",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            element = await response.parse()
            assert_matches_type(ElementFindResult, element, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_find_overload_4(self, async_client: AsyncMobilerun) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `device_id` but received ''"):
            await async_client.devices.elements.with_raw_response.find(
                device_id="",
                text_contains="x",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_find_overload_5(self, async_client: AsyncMobilerun) -> None:
        element = await async_client.devices.elements.find(
            device_id="deviceId",
            description_contains="x",
        )
        assert_matches_type(ElementFindResult, element, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_find_with_all_params_overload_5(self, async_client: AsyncMobilerun) -> None:
        element = await async_client.devices.elements.find(
            device_id="deviceId",
            description_contains="x",
            id="x",
            any_contains="x",
            description="x",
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
    async def test_raw_response_find_overload_5(self, async_client: AsyncMobilerun) -> None:
        response = await async_client.devices.elements.with_raw_response.find(
            device_id="deviceId",
            description_contains="x",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        element = await response.parse()
        assert_matches_type(ElementFindResult, element, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_find_overload_5(self, async_client: AsyncMobilerun) -> None:
        async with async_client.devices.elements.with_streaming_response.find(
            device_id="deviceId",
            description_contains="x",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            element = await response.parse()
            assert_matches_type(ElementFindResult, element, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_find_overload_5(self, async_client: AsyncMobilerun) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `device_id` but received ''"):
            await async_client.devices.elements.with_raw_response.find(
                device_id="",
                description_contains="x",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_find_overload_6(self, async_client: AsyncMobilerun) -> None:
        element = await async_client.devices.elements.find(
            device_id="deviceId",
            any_contains="x",
        )
        assert_matches_type(ElementFindResult, element, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_find_with_all_params_overload_6(self, async_client: AsyncMobilerun) -> None:
        element = await async_client.devices.elements.find(
            device_id="deviceId",
            any_contains="x",
            id="x",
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
    async def test_raw_response_find_overload_6(self, async_client: AsyncMobilerun) -> None:
        response = await async_client.devices.elements.with_raw_response.find(
            device_id="deviceId",
            any_contains="x",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        element = await response.parse()
        assert_matches_type(ElementFindResult, element, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_find_overload_6(self, async_client: AsyncMobilerun) -> None:
        async with async_client.devices.elements.with_streaming_response.find(
            device_id="deviceId",
            any_contains="x",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            element = await response.parse()
            assert_matches_type(ElementFindResult, element, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_find_overload_6(self, async_client: AsyncMobilerun) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `device_id` but received ''"):
            await async_client.devices.elements.with_raw_response.find(
                device_id="",
                any_contains="x",
            )
