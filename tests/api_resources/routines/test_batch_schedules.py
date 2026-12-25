# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from tests.utils import assert_matches_type
from mobilerun_sdk import Mobilerun, AsyncMobilerun
from mobilerun_sdk._utils import parse_datetime
from mobilerun_sdk.types.routines import (
    BatchScheduleListResponse,
    BatchScheduleCreateResponse,
    BatchScheduleUpdateResponse,
    BatchScheduleRetrieveResponse,
)

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestBatchSchedules:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create(self, client: Mobilerun) -> None:
        batch_schedule = client.routines.batch_schedules.create(
            flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            batch_template={"items": [{}]},
            name="x",
            rules=[
                {
                    "date_time": parse_datetime("2019-12-27T18:11:19.117Z"),
                    "type": "once",
                }
            ],
            time_zone="timeZone",
        )
        assert_matches_type(BatchScheduleCreateResponse, batch_schedule, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create_with_all_params(self, client: Mobilerun) -> None:
        batch_schedule = client.routines.batch_schedules.create(
            flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            batch_template={
                "items": [{"payload": {"foo": "bar"}}],
                "active_deadline_seconds": 60,
                "backoff_limit_per_item": 0,
                "device_ids": ["182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e"],
                "max_failed_items": 0,
                "parallelism": 1,
            },
            name="x",
            rules=[
                {
                    "date_time": parse_datetime("2019-12-27T18:11:19.117Z"),
                    "type": "once",
                }
            ],
            time_zone="timeZone",
            starting_deadline_seconds=60,
            suspend=True,
        )
        assert_matches_type(BatchScheduleCreateResponse, batch_schedule, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_create(self, client: Mobilerun) -> None:
        response = client.routines.batch_schedules.with_raw_response.create(
            flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            batch_template={"items": [{}]},
            name="x",
            rules=[
                {
                    "date_time": parse_datetime("2019-12-27T18:11:19.117Z"),
                    "type": "once",
                }
            ],
            time_zone="timeZone",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        batch_schedule = response.parse()
        assert_matches_type(BatchScheduleCreateResponse, batch_schedule, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_create(self, client: Mobilerun) -> None:
        with client.routines.batch_schedules.with_streaming_response.create(
            flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            batch_template={"items": [{}]},
            name="x",
            rules=[
                {
                    "date_time": parse_datetime("2019-12-27T18:11:19.117Z"),
                    "type": "once",
                }
            ],
            time_zone="timeZone",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            batch_schedule = response.parse()
            assert_matches_type(BatchScheduleCreateResponse, batch_schedule, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_create(self, client: Mobilerun) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `flow_id` but received ''"):
            client.routines.batch_schedules.with_raw_response.create(
                flow_id="",
                batch_template={"items": [{}]},
                name="x",
                rules=[
                    {
                        "date_time": parse_datetime("2019-12-27T18:11:19.117Z"),
                        "type": "once",
                    }
                ],
                time_zone="timeZone",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_retrieve(self, client: Mobilerun) -> None:
        batch_schedule = client.routines.batch_schedules.retrieve(
            schedule_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert_matches_type(BatchScheduleRetrieveResponse, batch_schedule, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_retrieve(self, client: Mobilerun) -> None:
        response = client.routines.batch_schedules.with_raw_response.retrieve(
            schedule_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        batch_schedule = response.parse()
        assert_matches_type(BatchScheduleRetrieveResponse, batch_schedule, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_retrieve(self, client: Mobilerun) -> None:
        with client.routines.batch_schedules.with_streaming_response.retrieve(
            schedule_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            batch_schedule = response.parse()
            assert_matches_type(BatchScheduleRetrieveResponse, batch_schedule, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_retrieve(self, client: Mobilerun) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `flow_id` but received ''"):
            client.routines.batch_schedules.with_raw_response.retrieve(
                schedule_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                flow_id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `schedule_id` but received ''"):
            client.routines.batch_schedules.with_raw_response.retrieve(
                schedule_id="",
                flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_update(self, client: Mobilerun) -> None:
        batch_schedule = client.routines.batch_schedules.update(
            schedule_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert_matches_type(BatchScheduleUpdateResponse, batch_schedule, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_update_with_all_params(self, client: Mobilerun) -> None:
        batch_schedule = client.routines.batch_schedules.update(
            schedule_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            batch_template={
                "items": [{"payload": {"foo": "bar"}}],
                "active_deadline_seconds": 60,
                "backoff_limit_per_item": 0,
                "device_ids": ["182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e"],
                "max_failed_items": 0,
                "parallelism": 1,
            },
            name="x",
            rules=[
                {
                    "date_time": parse_datetime("2019-12-27T18:11:19.117Z"),
                    "type": "once",
                }
            ],
            starting_deadline_seconds=60,
            suspend=True,
            time_zone="timeZone",
        )
        assert_matches_type(BatchScheduleUpdateResponse, batch_schedule, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_update(self, client: Mobilerun) -> None:
        response = client.routines.batch_schedules.with_raw_response.update(
            schedule_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        batch_schedule = response.parse()
        assert_matches_type(BatchScheduleUpdateResponse, batch_schedule, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_update(self, client: Mobilerun) -> None:
        with client.routines.batch_schedules.with_streaming_response.update(
            schedule_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            batch_schedule = response.parse()
            assert_matches_type(BatchScheduleUpdateResponse, batch_schedule, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_update(self, client: Mobilerun) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `flow_id` but received ''"):
            client.routines.batch_schedules.with_raw_response.update(
                schedule_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                flow_id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `schedule_id` but received ''"):
            client.routines.batch_schedules.with_raw_response.update(
                schedule_id="",
                flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list(self, client: Mobilerun) -> None:
        batch_schedule = client.routines.batch_schedules.list(
            flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert_matches_type(BatchScheduleListResponse, batch_schedule, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list_with_all_params(self, client: Mobilerun) -> None:
        batch_schedule = client.routines.batch_schedules.list(
            flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            page=1,
            page_size=1,
        )
        assert_matches_type(BatchScheduleListResponse, batch_schedule, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_list(self, client: Mobilerun) -> None:
        response = client.routines.batch_schedules.with_raw_response.list(
            flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        batch_schedule = response.parse()
        assert_matches_type(BatchScheduleListResponse, batch_schedule, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_list(self, client: Mobilerun) -> None:
        with client.routines.batch_schedules.with_streaming_response.list(
            flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            batch_schedule = response.parse()
            assert_matches_type(BatchScheduleListResponse, batch_schedule, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_list(self, client: Mobilerun) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `flow_id` but received ''"):
            client.routines.batch_schedules.with_raw_response.list(
                flow_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_delete(self, client: Mobilerun) -> None:
        batch_schedule = client.routines.batch_schedules.delete(
            schedule_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert batch_schedule is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_delete(self, client: Mobilerun) -> None:
        response = client.routines.batch_schedules.with_raw_response.delete(
            schedule_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        batch_schedule = response.parse()
        assert batch_schedule is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_delete(self, client: Mobilerun) -> None:
        with client.routines.batch_schedules.with_streaming_response.delete(
            schedule_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            batch_schedule = response.parse()
            assert batch_schedule is None

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_delete(self, client: Mobilerun) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `flow_id` but received ''"):
            client.routines.batch_schedules.with_raw_response.delete(
                schedule_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                flow_id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `schedule_id` but received ''"):
            client.routines.batch_schedules.with_raw_response.delete(
                schedule_id="",
                flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            )


class TestAsyncBatchSchedules:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create(self, async_client: AsyncMobilerun) -> None:
        batch_schedule = await async_client.routines.batch_schedules.create(
            flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            batch_template={"items": [{}]},
            name="x",
            rules=[
                {
                    "date_time": parse_datetime("2019-12-27T18:11:19.117Z"),
                    "type": "once",
                }
            ],
            time_zone="timeZone",
        )
        assert_matches_type(BatchScheduleCreateResponse, batch_schedule, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create_with_all_params(self, async_client: AsyncMobilerun) -> None:
        batch_schedule = await async_client.routines.batch_schedules.create(
            flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            batch_template={
                "items": [{"payload": {"foo": "bar"}}],
                "active_deadline_seconds": 60,
                "backoff_limit_per_item": 0,
                "device_ids": ["182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e"],
                "max_failed_items": 0,
                "parallelism": 1,
            },
            name="x",
            rules=[
                {
                    "date_time": parse_datetime("2019-12-27T18:11:19.117Z"),
                    "type": "once",
                }
            ],
            time_zone="timeZone",
            starting_deadline_seconds=60,
            suspend=True,
        )
        assert_matches_type(BatchScheduleCreateResponse, batch_schedule, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_create(self, async_client: AsyncMobilerun) -> None:
        response = await async_client.routines.batch_schedules.with_raw_response.create(
            flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            batch_template={"items": [{}]},
            name="x",
            rules=[
                {
                    "date_time": parse_datetime("2019-12-27T18:11:19.117Z"),
                    "type": "once",
                }
            ],
            time_zone="timeZone",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        batch_schedule = await response.parse()
        assert_matches_type(BatchScheduleCreateResponse, batch_schedule, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_create(self, async_client: AsyncMobilerun) -> None:
        async with async_client.routines.batch_schedules.with_streaming_response.create(
            flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            batch_template={"items": [{}]},
            name="x",
            rules=[
                {
                    "date_time": parse_datetime("2019-12-27T18:11:19.117Z"),
                    "type": "once",
                }
            ],
            time_zone="timeZone",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            batch_schedule = await response.parse()
            assert_matches_type(BatchScheduleCreateResponse, batch_schedule, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_create(self, async_client: AsyncMobilerun) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `flow_id` but received ''"):
            await async_client.routines.batch_schedules.with_raw_response.create(
                flow_id="",
                batch_template={"items": [{}]},
                name="x",
                rules=[
                    {
                        "date_time": parse_datetime("2019-12-27T18:11:19.117Z"),
                        "type": "once",
                    }
                ],
                time_zone="timeZone",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_retrieve(self, async_client: AsyncMobilerun) -> None:
        batch_schedule = await async_client.routines.batch_schedules.retrieve(
            schedule_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert_matches_type(BatchScheduleRetrieveResponse, batch_schedule, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_retrieve(self, async_client: AsyncMobilerun) -> None:
        response = await async_client.routines.batch_schedules.with_raw_response.retrieve(
            schedule_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        batch_schedule = await response.parse()
        assert_matches_type(BatchScheduleRetrieveResponse, batch_schedule, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_retrieve(self, async_client: AsyncMobilerun) -> None:
        async with async_client.routines.batch_schedules.with_streaming_response.retrieve(
            schedule_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            batch_schedule = await response.parse()
            assert_matches_type(BatchScheduleRetrieveResponse, batch_schedule, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_retrieve(self, async_client: AsyncMobilerun) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `flow_id` but received ''"):
            await async_client.routines.batch_schedules.with_raw_response.retrieve(
                schedule_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                flow_id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `schedule_id` but received ''"):
            await async_client.routines.batch_schedules.with_raw_response.retrieve(
                schedule_id="",
                flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_update(self, async_client: AsyncMobilerun) -> None:
        batch_schedule = await async_client.routines.batch_schedules.update(
            schedule_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert_matches_type(BatchScheduleUpdateResponse, batch_schedule, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_update_with_all_params(self, async_client: AsyncMobilerun) -> None:
        batch_schedule = await async_client.routines.batch_schedules.update(
            schedule_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            batch_template={
                "items": [{"payload": {"foo": "bar"}}],
                "active_deadline_seconds": 60,
                "backoff_limit_per_item": 0,
                "device_ids": ["182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e"],
                "max_failed_items": 0,
                "parallelism": 1,
            },
            name="x",
            rules=[
                {
                    "date_time": parse_datetime("2019-12-27T18:11:19.117Z"),
                    "type": "once",
                }
            ],
            starting_deadline_seconds=60,
            suspend=True,
            time_zone="timeZone",
        )
        assert_matches_type(BatchScheduleUpdateResponse, batch_schedule, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_update(self, async_client: AsyncMobilerun) -> None:
        response = await async_client.routines.batch_schedules.with_raw_response.update(
            schedule_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        batch_schedule = await response.parse()
        assert_matches_type(BatchScheduleUpdateResponse, batch_schedule, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_update(self, async_client: AsyncMobilerun) -> None:
        async with async_client.routines.batch_schedules.with_streaming_response.update(
            schedule_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            batch_schedule = await response.parse()
            assert_matches_type(BatchScheduleUpdateResponse, batch_schedule, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_update(self, async_client: AsyncMobilerun) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `flow_id` but received ''"):
            await async_client.routines.batch_schedules.with_raw_response.update(
                schedule_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                flow_id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `schedule_id` but received ''"):
            await async_client.routines.batch_schedules.with_raw_response.update(
                schedule_id="",
                flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list(self, async_client: AsyncMobilerun) -> None:
        batch_schedule = await async_client.routines.batch_schedules.list(
            flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert_matches_type(BatchScheduleListResponse, batch_schedule, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list_with_all_params(self, async_client: AsyncMobilerun) -> None:
        batch_schedule = await async_client.routines.batch_schedules.list(
            flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            page=1,
            page_size=1,
        )
        assert_matches_type(BatchScheduleListResponse, batch_schedule, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_list(self, async_client: AsyncMobilerun) -> None:
        response = await async_client.routines.batch_schedules.with_raw_response.list(
            flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        batch_schedule = await response.parse()
        assert_matches_type(BatchScheduleListResponse, batch_schedule, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncMobilerun) -> None:
        async with async_client.routines.batch_schedules.with_streaming_response.list(
            flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            batch_schedule = await response.parse()
            assert_matches_type(BatchScheduleListResponse, batch_schedule, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_list(self, async_client: AsyncMobilerun) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `flow_id` but received ''"):
            await async_client.routines.batch_schedules.with_raw_response.list(
                flow_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_delete(self, async_client: AsyncMobilerun) -> None:
        batch_schedule = await async_client.routines.batch_schedules.delete(
            schedule_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert batch_schedule is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_delete(self, async_client: AsyncMobilerun) -> None:
        response = await async_client.routines.batch_schedules.with_raw_response.delete(
            schedule_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        batch_schedule = await response.parse()
        assert batch_schedule is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_delete(self, async_client: AsyncMobilerun) -> None:
        async with async_client.routines.batch_schedules.with_streaming_response.delete(
            schedule_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            batch_schedule = await response.parse()
            assert batch_schedule is None

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_delete(self, async_client: AsyncMobilerun) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `flow_id` but received ''"):
            await async_client.routines.batch_schedules.with_raw_response.delete(
                schedule_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                flow_id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `schedule_id` but received ''"):
            await async_client.routines.batch_schedules.with_raw_response.delete(
                schedule_id="",
                flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            )
