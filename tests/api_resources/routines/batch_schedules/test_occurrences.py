# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from tests.utils import assert_matches_type
from mobilerun_sdk import Mobilerun, AsyncMobilerun
from mobilerun_sdk.types.routines.batch_schedules import (
    OccurrenceListResponse,
    OccurrenceUpdateResponse,
)

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestOccurrences:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_update(self, client: Mobilerun) -> None:
        occurrence = client.routines.batch_schedules.occurrences.update(
            occurrence_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            schedule_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            status="planned",
        )
        assert_matches_type(OccurrenceUpdateResponse, occurrence, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_update(self, client: Mobilerun) -> None:
        response = client.routines.batch_schedules.occurrences.with_raw_response.update(
            occurrence_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            schedule_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            status="planned",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        occurrence = response.parse()
        assert_matches_type(OccurrenceUpdateResponse, occurrence, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_update(self, client: Mobilerun) -> None:
        with client.routines.batch_schedules.occurrences.with_streaming_response.update(
            occurrence_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            schedule_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            status="planned",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            occurrence = response.parse()
            assert_matches_type(OccurrenceUpdateResponse, occurrence, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_update(self, client: Mobilerun) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `flow_id` but received ''"):
            client.routines.batch_schedules.occurrences.with_raw_response.update(
                occurrence_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                flow_id="",
                schedule_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                status="planned",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `schedule_id` but received ''"):
            client.routines.batch_schedules.occurrences.with_raw_response.update(
                occurrence_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                schedule_id="",
                status="planned",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `occurrence_id` but received ''"):
            client.routines.batch_schedules.occurrences.with_raw_response.update(
                occurrence_id="",
                flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                schedule_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                status="planned",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list(self, client: Mobilerun) -> None:
        occurrence = client.routines.batch_schedules.occurrences.list(
            schedule_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert_matches_type(OccurrenceListResponse, occurrence, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list_with_all_params(self, client: Mobilerun) -> None:
        occurrence = client.routines.batch_schedules.occurrences.list(
            schedule_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            page=1,
            page_size=1,
            status="upcoming",
        )
        assert_matches_type(OccurrenceListResponse, occurrence, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_list(self, client: Mobilerun) -> None:
        response = client.routines.batch_schedules.occurrences.with_raw_response.list(
            schedule_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        occurrence = response.parse()
        assert_matches_type(OccurrenceListResponse, occurrence, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_list(self, client: Mobilerun) -> None:
        with client.routines.batch_schedules.occurrences.with_streaming_response.list(
            schedule_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            occurrence = response.parse()
            assert_matches_type(OccurrenceListResponse, occurrence, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_list(self, client: Mobilerun) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `flow_id` but received ''"):
            client.routines.batch_schedules.occurrences.with_raw_response.list(
                schedule_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                flow_id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `schedule_id` but received ''"):
            client.routines.batch_schedules.occurrences.with_raw_response.list(
                schedule_id="",
                flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            )


class TestAsyncOccurrences:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_update(self, async_client: AsyncMobilerun) -> None:
        occurrence = await async_client.routines.batch_schedules.occurrences.update(
            occurrence_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            schedule_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            status="planned",
        )
        assert_matches_type(OccurrenceUpdateResponse, occurrence, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_update(self, async_client: AsyncMobilerun) -> None:
        response = await async_client.routines.batch_schedules.occurrences.with_raw_response.update(
            occurrence_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            schedule_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            status="planned",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        occurrence = await response.parse()
        assert_matches_type(OccurrenceUpdateResponse, occurrence, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_update(self, async_client: AsyncMobilerun) -> None:
        async with async_client.routines.batch_schedules.occurrences.with_streaming_response.update(
            occurrence_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            schedule_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            status="planned",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            occurrence = await response.parse()
            assert_matches_type(OccurrenceUpdateResponse, occurrence, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_update(self, async_client: AsyncMobilerun) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `flow_id` but received ''"):
            await async_client.routines.batch_schedules.occurrences.with_raw_response.update(
                occurrence_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                flow_id="",
                schedule_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                status="planned",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `schedule_id` but received ''"):
            await async_client.routines.batch_schedules.occurrences.with_raw_response.update(
                occurrence_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                schedule_id="",
                status="planned",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `occurrence_id` but received ''"):
            await async_client.routines.batch_schedules.occurrences.with_raw_response.update(
                occurrence_id="",
                flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                schedule_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                status="planned",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list(self, async_client: AsyncMobilerun) -> None:
        occurrence = await async_client.routines.batch_schedules.occurrences.list(
            schedule_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert_matches_type(OccurrenceListResponse, occurrence, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list_with_all_params(self, async_client: AsyncMobilerun) -> None:
        occurrence = await async_client.routines.batch_schedules.occurrences.list(
            schedule_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            page=1,
            page_size=1,
            status="upcoming",
        )
        assert_matches_type(OccurrenceListResponse, occurrence, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_list(self, async_client: AsyncMobilerun) -> None:
        response = await async_client.routines.batch_schedules.occurrences.with_raw_response.list(
            schedule_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        occurrence = await response.parse()
        assert_matches_type(OccurrenceListResponse, occurrence, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncMobilerun) -> None:
        async with async_client.routines.batch_schedules.occurrences.with_streaming_response.list(
            schedule_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            occurrence = await response.parse()
            assert_matches_type(OccurrenceListResponse, occurrence, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_list(self, async_client: AsyncMobilerun) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `flow_id` but received ''"):
            await async_client.routines.batch_schedules.occurrences.with_raw_response.list(
                schedule_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                flow_id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `schedule_id` but received ''"):
            await async_client.routines.batch_schedules.occurrences.with_raw_response.list(
                schedule_id="",
                flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            )
