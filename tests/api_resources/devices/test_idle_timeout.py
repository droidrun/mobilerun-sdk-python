# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from tests.utils import assert_matches_type
from mobilerun_sdk import Mobilerun, AsyncMobilerun
from mobilerun_sdk.types.devices import (
    IdleTimeoutUpdateResponse,
    IdleTimeoutRetrieveResponse,
)

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestIdleTimeout:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_retrieve(self, client: Mobilerun) -> None:
        idle_timeout = client.devices.idle_timeout.retrieve()
        assert_matches_type(IdleTimeoutRetrieveResponse, idle_timeout, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_retrieve(self, client: Mobilerun) -> None:
        response = client.devices.idle_timeout.with_raw_response.retrieve()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        idle_timeout = response.parse()
        assert_matches_type(IdleTimeoutRetrieveResponse, idle_timeout, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_retrieve(self, client: Mobilerun) -> None:
        with client.devices.idle_timeout.with_streaming_response.retrieve() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            idle_timeout = response.parse()
            assert_matches_type(IdleTimeoutRetrieveResponse, idle_timeout, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_update(self, client: Mobilerun) -> None:
        idle_timeout = client.devices.idle_timeout.update(
            minutes=0,
        )
        assert_matches_type(IdleTimeoutUpdateResponse, idle_timeout, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_update(self, client: Mobilerun) -> None:
        response = client.devices.idle_timeout.with_raw_response.update(
            minutes=0,
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        idle_timeout = response.parse()
        assert_matches_type(IdleTimeoutUpdateResponse, idle_timeout, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_update(self, client: Mobilerun) -> None:
        with client.devices.idle_timeout.with_streaming_response.update(
            minutes=0,
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            idle_timeout = response.parse()
            assert_matches_type(IdleTimeoutUpdateResponse, idle_timeout, path=["response"])

        assert cast(Any, response.is_closed) is True


class TestAsyncIdleTimeout:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_retrieve(self, async_client: AsyncMobilerun) -> None:
        idle_timeout = await async_client.devices.idle_timeout.retrieve()
        assert_matches_type(IdleTimeoutRetrieveResponse, idle_timeout, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_retrieve(self, async_client: AsyncMobilerun) -> None:
        response = await async_client.devices.idle_timeout.with_raw_response.retrieve()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        idle_timeout = await response.parse()
        assert_matches_type(IdleTimeoutRetrieveResponse, idle_timeout, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_retrieve(self, async_client: AsyncMobilerun) -> None:
        async with async_client.devices.idle_timeout.with_streaming_response.retrieve() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            idle_timeout = await response.parse()
            assert_matches_type(IdleTimeoutRetrieveResponse, idle_timeout, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_update(self, async_client: AsyncMobilerun) -> None:
        idle_timeout = await async_client.devices.idle_timeout.update(
            minutes=0,
        )
        assert_matches_type(IdleTimeoutUpdateResponse, idle_timeout, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_update(self, async_client: AsyncMobilerun) -> None:
        response = await async_client.devices.idle_timeout.with_raw_response.update(
            minutes=0,
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        idle_timeout = await response.parse()
        assert_matches_type(IdleTimeoutUpdateResponse, idle_timeout, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_update(self, async_client: AsyncMobilerun) -> None:
        async with async_client.devices.idle_timeout.with_streaming_response.update(
            minutes=0,
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            idle_timeout = await response.parse()
            assert_matches_type(IdleTimeoutUpdateResponse, idle_timeout, path=["response"])

        assert cast(Any, response.is_closed) is True
