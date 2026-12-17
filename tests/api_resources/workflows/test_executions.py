# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from tests.utils import assert_matches_type
from mobilerun_sdk import Mobilerun, AsyncMobilerun
from mobilerun_sdk._utils import parse_datetime
from mobilerun_sdk.types.workflows import (
    ExecutionListResponse,
    ExecutionAbortResponse,
    ExecutionRetrieveResponse,
    ExecutionGetMetricsResponse,
)

# pyright: reportDeprecated=false

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestExecutions:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_retrieve(self, client: Mobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            execution = client.workflows.executions.retrieve(
                execution_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            )

        assert_matches_type(ExecutionRetrieveResponse, execution, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_retrieve_with_all_params(self, client: Mobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            execution = client.workflows.executions.retrieve(
                execution_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                include="input",
            )

        assert_matches_type(ExecutionRetrieveResponse, execution, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_retrieve(self, client: Mobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            response = client.workflows.executions.with_raw_response.retrieve(
                execution_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        execution = response.parse()
        assert_matches_type(ExecutionRetrieveResponse, execution, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_retrieve(self, client: Mobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            with client.workflows.executions.with_streaming_response.retrieve(
                execution_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            ) as response:
                assert not response.is_closed
                assert response.http_request.headers.get("X-Stainless-Lang") == "python"

                execution = response.parse()
                assert_matches_type(ExecutionRetrieveResponse, execution, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_retrieve(self, client: Mobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            with pytest.raises(ValueError, match=r"Expected a non-empty value for `execution_id` but received ''"):
                client.workflows.executions.with_raw_response.retrieve(
                    execution_id="",
                )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list(self, client: Mobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            execution = client.workflows.executions.list()

        assert_matches_type(ExecutionListResponse, execution, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list_with_all_params(self, client: Mobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            execution = client.workflows.executions.list(
                agent_id=["182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e"],
                batch_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                flow_id=["182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e"],
                from_=parse_datetime("2019-12-27T18:11:19.117Z"),
                invocation_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                kind=["live"],
                order_by="startedAt",
                order_by_direction="asc",
                page=1,
                page_size=1,
                per_flow=1,
                search="x",
                status=["pending"],
                to=parse_datetime("2019-12-27T18:11:19.117Z"),
                trigger_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            )

        assert_matches_type(ExecutionListResponse, execution, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_list(self, client: Mobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            response = client.workflows.executions.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        execution = response.parse()
        assert_matches_type(ExecutionListResponse, execution, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_list(self, client: Mobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            with client.workflows.executions.with_streaming_response.list() as response:
                assert not response.is_closed
                assert response.http_request.headers.get("X-Stainless-Lang") == "python"

                execution = response.parse()
                assert_matches_type(ExecutionListResponse, execution, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_abort(self, client: Mobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            execution = client.workflows.executions.abort(
                "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            )

        assert_matches_type(ExecutionAbortResponse, execution, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_abort(self, client: Mobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            response = client.workflows.executions.with_raw_response.abort(
                "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        execution = response.parse()
        assert_matches_type(ExecutionAbortResponse, execution, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_abort(self, client: Mobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            with client.workflows.executions.with_streaming_response.abort(
                "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            ) as response:
                assert not response.is_closed
                assert response.http_request.headers.get("X-Stainless-Lang") == "python"

                execution = response.parse()
                assert_matches_type(ExecutionAbortResponse, execution, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_abort(self, client: Mobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            with pytest.raises(ValueError, match=r"Expected a non-empty value for `execution_id` but received ''"):
                client.workflows.executions.with_raw_response.abort(
                    "",
                )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_get_metrics(self, client: Mobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            execution = client.workflows.executions.get_metrics()

        assert_matches_type(ExecutionGetMetricsResponse, execution, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_get_metrics_with_all_params(self, client: Mobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            execution = client.workflows.executions.get_metrics(
                flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                from_=parse_datetime("2019-12-27T18:11:19.117Z"),
                interval="day",
                timezone="timezone",
                to=parse_datetime("2019-12-27T18:11:19.117Z"),
                trigger_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            )

        assert_matches_type(ExecutionGetMetricsResponse, execution, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_get_metrics(self, client: Mobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            response = client.workflows.executions.with_raw_response.get_metrics()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        execution = response.parse()
        assert_matches_type(ExecutionGetMetricsResponse, execution, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_get_metrics(self, client: Mobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            with client.workflows.executions.with_streaming_response.get_metrics() as response:
                assert not response.is_closed
                assert response.http_request.headers.get("X-Stainless-Lang") == "python"

                execution = response.parse()
                assert_matches_type(ExecutionGetMetricsResponse, execution, path=["response"])

        assert cast(Any, response.is_closed) is True


class TestAsyncExecutions:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_retrieve(self, async_client: AsyncMobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            execution = await async_client.workflows.executions.retrieve(
                execution_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            )

        assert_matches_type(ExecutionRetrieveResponse, execution, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_retrieve_with_all_params(self, async_client: AsyncMobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            execution = await async_client.workflows.executions.retrieve(
                execution_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                include="input",
            )

        assert_matches_type(ExecutionRetrieveResponse, execution, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_retrieve(self, async_client: AsyncMobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            response = await async_client.workflows.executions.with_raw_response.retrieve(
                execution_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        execution = await response.parse()
        assert_matches_type(ExecutionRetrieveResponse, execution, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_retrieve(self, async_client: AsyncMobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            async with async_client.workflows.executions.with_streaming_response.retrieve(
                execution_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            ) as response:
                assert not response.is_closed
                assert response.http_request.headers.get("X-Stainless-Lang") == "python"

                execution = await response.parse()
                assert_matches_type(ExecutionRetrieveResponse, execution, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_retrieve(self, async_client: AsyncMobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            with pytest.raises(ValueError, match=r"Expected a non-empty value for `execution_id` but received ''"):
                await async_client.workflows.executions.with_raw_response.retrieve(
                    execution_id="",
                )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list(self, async_client: AsyncMobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            execution = await async_client.workflows.executions.list()

        assert_matches_type(ExecutionListResponse, execution, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list_with_all_params(self, async_client: AsyncMobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            execution = await async_client.workflows.executions.list(
                agent_id=["182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e"],
                batch_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                flow_id=["182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e"],
                from_=parse_datetime("2019-12-27T18:11:19.117Z"),
                invocation_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                kind=["live"],
                order_by="startedAt",
                order_by_direction="asc",
                page=1,
                page_size=1,
                per_flow=1,
                search="x",
                status=["pending"],
                to=parse_datetime("2019-12-27T18:11:19.117Z"),
                trigger_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            )

        assert_matches_type(ExecutionListResponse, execution, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_list(self, async_client: AsyncMobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            response = await async_client.workflows.executions.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        execution = await response.parse()
        assert_matches_type(ExecutionListResponse, execution, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncMobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            async with async_client.workflows.executions.with_streaming_response.list() as response:
                assert not response.is_closed
                assert response.http_request.headers.get("X-Stainless-Lang") == "python"

                execution = await response.parse()
                assert_matches_type(ExecutionListResponse, execution, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_abort(self, async_client: AsyncMobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            execution = await async_client.workflows.executions.abort(
                "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            )

        assert_matches_type(ExecutionAbortResponse, execution, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_abort(self, async_client: AsyncMobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            response = await async_client.workflows.executions.with_raw_response.abort(
                "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        execution = await response.parse()
        assert_matches_type(ExecutionAbortResponse, execution, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_abort(self, async_client: AsyncMobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            async with async_client.workflows.executions.with_streaming_response.abort(
                "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            ) as response:
                assert not response.is_closed
                assert response.http_request.headers.get("X-Stainless-Lang") == "python"

                execution = await response.parse()
                assert_matches_type(ExecutionAbortResponse, execution, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_abort(self, async_client: AsyncMobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            with pytest.raises(ValueError, match=r"Expected a non-empty value for `execution_id` but received ''"):
                await async_client.workflows.executions.with_raw_response.abort(
                    "",
                )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_get_metrics(self, async_client: AsyncMobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            execution = await async_client.workflows.executions.get_metrics()

        assert_matches_type(ExecutionGetMetricsResponse, execution, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_get_metrics_with_all_params(self, async_client: AsyncMobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            execution = await async_client.workflows.executions.get_metrics(
                flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                from_=parse_datetime("2019-12-27T18:11:19.117Z"),
                interval="day",
                timezone="timezone",
                to=parse_datetime("2019-12-27T18:11:19.117Z"),
                trigger_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            )

        assert_matches_type(ExecutionGetMetricsResponse, execution, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_get_metrics(self, async_client: AsyncMobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            response = await async_client.workflows.executions.with_raw_response.get_metrics()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        execution = await response.parse()
        assert_matches_type(ExecutionGetMetricsResponse, execution, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_get_metrics(self, async_client: AsyncMobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            async with async_client.workflows.executions.with_streaming_response.get_metrics() as response:
                assert not response.is_closed
                assert response.http_request.headers.get("X-Stainless-Lang") == "python"

                execution = await response.parse()
                assert_matches_type(ExecutionGetMetricsResponse, execution, path=["response"])

        assert cast(Any, response.is_closed) is True
