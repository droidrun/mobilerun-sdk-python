# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from tests.utils import assert_matches_type
from mobilerun_sdk import Mobilerun, AsyncMobilerun
from mobilerun_sdk.types import (
    CommerceBalanceResponse,
    CommerceCatalogResponse,
    CommerceDevicesResponse,
)

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestCommerce:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_balance(self, client: Mobilerun) -> None:
        commerce = client.commerce.balance()
        assert_matches_type(CommerceBalanceResponse, commerce, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_balance(self, client: Mobilerun) -> None:
        response = client.commerce.with_raw_response.balance()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        commerce = response.parse()
        assert_matches_type(CommerceBalanceResponse, commerce, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_balance(self, client: Mobilerun) -> None:
        with client.commerce.with_streaming_response.balance() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            commerce = response.parse()
            assert_matches_type(CommerceBalanceResponse, commerce, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_catalog(self, client: Mobilerun) -> None:
        commerce = client.commerce.catalog()
        assert_matches_type(CommerceCatalogResponse, commerce, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_catalog_with_all_params(self, client: Mobilerun) -> None:
        commerce = client.commerce.catalog(
            category="plan",
        )
        assert_matches_type(CommerceCatalogResponse, commerce, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_catalog(self, client: Mobilerun) -> None:
        response = client.commerce.with_raw_response.catalog()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        commerce = response.parse()
        assert_matches_type(CommerceCatalogResponse, commerce, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_catalog(self, client: Mobilerun) -> None:
        with client.commerce.with_streaming_response.catalog() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            commerce = response.parse()
            assert_matches_type(CommerceCatalogResponse, commerce, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_devices(self, client: Mobilerun) -> None:
        commerce = client.commerce.devices()
        assert_matches_type(CommerceDevicesResponse, commerce, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_devices(self, client: Mobilerun) -> None:
        response = client.commerce.with_raw_response.devices()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        commerce = response.parse()
        assert_matches_type(CommerceDevicesResponse, commerce, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_devices(self, client: Mobilerun) -> None:
        with client.commerce.with_streaming_response.devices() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            commerce = response.parse()
            assert_matches_type(CommerceDevicesResponse, commerce, path=["response"])

        assert cast(Any, response.is_closed) is True


class TestAsyncCommerce:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_balance(self, async_client: AsyncMobilerun) -> None:
        commerce = await async_client.commerce.balance()
        assert_matches_type(CommerceBalanceResponse, commerce, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_balance(self, async_client: AsyncMobilerun) -> None:
        response = await async_client.commerce.with_raw_response.balance()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        commerce = await response.parse()
        assert_matches_type(CommerceBalanceResponse, commerce, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_balance(self, async_client: AsyncMobilerun) -> None:
        async with async_client.commerce.with_streaming_response.balance() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            commerce = await response.parse()
            assert_matches_type(CommerceBalanceResponse, commerce, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_catalog(self, async_client: AsyncMobilerun) -> None:
        commerce = await async_client.commerce.catalog()
        assert_matches_type(CommerceCatalogResponse, commerce, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_catalog_with_all_params(self, async_client: AsyncMobilerun) -> None:
        commerce = await async_client.commerce.catalog(
            category="plan",
        )
        assert_matches_type(CommerceCatalogResponse, commerce, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_catalog(self, async_client: AsyncMobilerun) -> None:
        response = await async_client.commerce.with_raw_response.catalog()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        commerce = await response.parse()
        assert_matches_type(CommerceCatalogResponse, commerce, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_catalog(self, async_client: AsyncMobilerun) -> None:
        async with async_client.commerce.with_streaming_response.catalog() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            commerce = await response.parse()
            assert_matches_type(CommerceCatalogResponse, commerce, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_devices(self, async_client: AsyncMobilerun) -> None:
        commerce = await async_client.commerce.devices()
        assert_matches_type(CommerceDevicesResponse, commerce, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_devices(self, async_client: AsyncMobilerun) -> None:
        response = await async_client.commerce.with_raw_response.devices()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        commerce = await response.parse()
        assert_matches_type(CommerceDevicesResponse, commerce, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_devices(self, async_client: AsyncMobilerun) -> None:
        async with async_client.commerce.with_streaming_response.devices() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            commerce = await response.parse()
            assert_matches_type(CommerceDevicesResponse, commerce, path=["response"])

        assert cast(Any, response.is_closed) is True
