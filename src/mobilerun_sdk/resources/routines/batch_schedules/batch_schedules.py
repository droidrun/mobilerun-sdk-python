# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Iterable

import httpx

from ...._types import Body, Omit, Query, Headers, NoneType, NotGiven, omit, not_given
from ...._utils import path_template, maybe_transform, async_maybe_transform
from ...._compat import cached_property
from .occurrences import (
    OccurrencesResource,
    AsyncOccurrencesResource,
    OccurrencesResourceWithRawResponse,
    AsyncOccurrencesResourceWithRawResponse,
    OccurrencesResourceWithStreamingResponse,
    AsyncOccurrencesResourceWithStreamingResponse,
)
from ...._resource import SyncAPIResource, AsyncAPIResource
from ...._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ...._base_client import make_request_options
from ....types.routines import batch_schedule_list_params, batch_schedule_create_params, batch_schedule_update_params
from ....types.routines.batch_schedule_list_response import BatchScheduleListResponse
from ....types.routines.batch_schedule_create_response import BatchScheduleCreateResponse
from ....types.routines.batch_schedule_update_response import BatchScheduleUpdateResponse
from ....types.routines.batch_schedule_retrieve_response import BatchScheduleRetrieveResponse

__all__ = ["BatchSchedulesResource", "AsyncBatchSchedulesResource"]


class BatchSchedulesResource(SyncAPIResource):
    @cached_property
    def occurrences(self) -> OccurrencesResource:
        return OccurrencesResource(self._client)

    @cached_property
    def with_raw_response(self) -> BatchSchedulesResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/droidrun/mobilerun-sdk-python#accessing-raw-response-data-eg-headers
        """
        return BatchSchedulesResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> BatchSchedulesResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/droidrun/mobilerun-sdk-python#with_streaming_response
        """
        return BatchSchedulesResourceWithStreamingResponse(self)

    def create(
        self,
        flow_id: str,
        *,
        batch_template: batch_schedule_create_params.BatchTemplate,
        name: str,
        rules: Iterable[batch_schedule_create_params.Rule],
        time_zone: str,
        starting_deadline_seconds: int | Omit = omit,
        suspend: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> BatchScheduleCreateResponse:
        """Saves a batch template and nominal start rules.

        Coincident rules start one
        batch. Occurrences are independent: after an outage or resume, every occurrence
        within its starting deadline starts its own batch. Supports Idempotency-Key; a
        replay returns the current schedule with the original 201 status.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not flow_id:
            raise ValueError(f"Expected a non-empty value for `flow_id` but received {flow_id!r}")
        return self._post(
            path_template("/routines/{flow_id}/batch-schedules", flow_id=flow_id),
            body=maybe_transform(
                {
                    "batch_template": batch_template,
                    "name": name,
                    "rules": rules,
                    "time_zone": time_zone,
                    "starting_deadline_seconds": starting_deadline_seconds,
                    "suspend": suspend,
                },
                batch_schedule_create_params.BatchScheduleCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=BatchScheduleCreateResponse,
        )

    def retrieve(
        self,
        schedule_id: str,
        *,
        flow_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> BatchScheduleRetrieveResponse:
        """
        Get a batch schedule

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not flow_id:
            raise ValueError(f"Expected a non-empty value for `flow_id` but received {flow_id!r}")
        if not schedule_id:
            raise ValueError(f"Expected a non-empty value for `schedule_id` but received {schedule_id!r}")
        return self._get(
            path_template(
                "/routines/{flow_id}/batch-schedules/{schedule_id}", flow_id=flow_id, schedule_id=schedule_id
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=BatchScheduleRetrieveResponse,
        )

    def update(
        self,
        schedule_id: str,
        *,
        flow_id: str,
        batch_template: batch_schedule_update_params.BatchTemplate | Omit = omit,
        name: str | Omit = omit,
        rules: Iterable[batch_schedule_update_params.Rule] | Omit = omit,
        starting_deadline_seconds: int | Omit = omit,
        suspend: bool | Omit = omit,
        time_zone: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> BatchScheduleUpdateResponse:
        """
        Rule changes materialise independent occurrences for the next 30 days, up to 50.
        Retained times keep their pause or skip choices. Suspension pauses firing
        without changing occurrences. Occurrences are independent: after an outage or
        resume, every occurrence within its starting deadline starts its own batch.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not flow_id:
            raise ValueError(f"Expected a non-empty value for `flow_id` but received {flow_id!r}")
        if not schedule_id:
            raise ValueError(f"Expected a non-empty value for `schedule_id` but received {schedule_id!r}")
        return self._patch(
            path_template(
                "/routines/{flow_id}/batch-schedules/{schedule_id}", flow_id=flow_id, schedule_id=schedule_id
            ),
            body=maybe_transform(
                {
                    "batch_template": batch_template,
                    "name": name,
                    "rules": rules,
                    "starting_deadline_seconds": starting_deadline_seconds,
                    "suspend": suspend,
                    "time_zone": time_zone,
                },
                batch_schedule_update_params.BatchScheduleUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=BatchScheduleUpdateResponse,
        )

    def list(
        self,
        flow_id: str,
        *,
        page: int | Omit = omit,
        page_size: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> BatchScheduleListResponse:
        """Newest first.

        Returns item counts without the saved items.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not flow_id:
            raise ValueError(f"Expected a non-empty value for `flow_id` but received {flow_id!r}")
        return self._get(
            path_template("/routines/{flow_id}/batch-schedules", flow_id=flow_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "page": page,
                        "page_size": page_size,
                    },
                    batch_schedule_list_params.BatchScheduleListParams,
                ),
            ),
            cast_to=BatchScheduleListResponse,
        )

    def delete(
        self,
        schedule_id: str,
        *,
        flow_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> None:
        """Stops future occurrences.

        Batches that already started keep running.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not flow_id:
            raise ValueError(f"Expected a non-empty value for `flow_id` but received {flow_id!r}")
        if not schedule_id:
            raise ValueError(f"Expected a non-empty value for `schedule_id` but received {schedule_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._delete(
            path_template(
                "/routines/{flow_id}/batch-schedules/{schedule_id}", flow_id=flow_id, schedule_id=schedule_id
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=NoneType,
        )


class AsyncBatchSchedulesResource(AsyncAPIResource):
    @cached_property
    def occurrences(self) -> AsyncOccurrencesResource:
        return AsyncOccurrencesResource(self._client)

    @cached_property
    def with_raw_response(self) -> AsyncBatchSchedulesResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/droidrun/mobilerun-sdk-python#accessing-raw-response-data-eg-headers
        """
        return AsyncBatchSchedulesResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncBatchSchedulesResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/droidrun/mobilerun-sdk-python#with_streaming_response
        """
        return AsyncBatchSchedulesResourceWithStreamingResponse(self)

    async def create(
        self,
        flow_id: str,
        *,
        batch_template: batch_schedule_create_params.BatchTemplate,
        name: str,
        rules: Iterable[batch_schedule_create_params.Rule],
        time_zone: str,
        starting_deadline_seconds: int | Omit = omit,
        suspend: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> BatchScheduleCreateResponse:
        """Saves a batch template and nominal start rules.

        Coincident rules start one
        batch. Occurrences are independent: after an outage or resume, every occurrence
        within its starting deadline starts its own batch. Supports Idempotency-Key; a
        replay returns the current schedule with the original 201 status.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not flow_id:
            raise ValueError(f"Expected a non-empty value for `flow_id` but received {flow_id!r}")
        return await self._post(
            path_template("/routines/{flow_id}/batch-schedules", flow_id=flow_id),
            body=await async_maybe_transform(
                {
                    "batch_template": batch_template,
                    "name": name,
                    "rules": rules,
                    "time_zone": time_zone,
                    "starting_deadline_seconds": starting_deadline_seconds,
                    "suspend": suspend,
                },
                batch_schedule_create_params.BatchScheduleCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=BatchScheduleCreateResponse,
        )

    async def retrieve(
        self,
        schedule_id: str,
        *,
        flow_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> BatchScheduleRetrieveResponse:
        """
        Get a batch schedule

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not flow_id:
            raise ValueError(f"Expected a non-empty value for `flow_id` but received {flow_id!r}")
        if not schedule_id:
            raise ValueError(f"Expected a non-empty value for `schedule_id` but received {schedule_id!r}")
        return await self._get(
            path_template(
                "/routines/{flow_id}/batch-schedules/{schedule_id}", flow_id=flow_id, schedule_id=schedule_id
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=BatchScheduleRetrieveResponse,
        )

    async def update(
        self,
        schedule_id: str,
        *,
        flow_id: str,
        batch_template: batch_schedule_update_params.BatchTemplate | Omit = omit,
        name: str | Omit = omit,
        rules: Iterable[batch_schedule_update_params.Rule] | Omit = omit,
        starting_deadline_seconds: int | Omit = omit,
        suspend: bool | Omit = omit,
        time_zone: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> BatchScheduleUpdateResponse:
        """
        Rule changes materialise independent occurrences for the next 30 days, up to 50.
        Retained times keep their pause or skip choices. Suspension pauses firing
        without changing occurrences. Occurrences are independent: after an outage or
        resume, every occurrence within its starting deadline starts its own batch.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not flow_id:
            raise ValueError(f"Expected a non-empty value for `flow_id` but received {flow_id!r}")
        if not schedule_id:
            raise ValueError(f"Expected a non-empty value for `schedule_id` but received {schedule_id!r}")
        return await self._patch(
            path_template(
                "/routines/{flow_id}/batch-schedules/{schedule_id}", flow_id=flow_id, schedule_id=schedule_id
            ),
            body=await async_maybe_transform(
                {
                    "batch_template": batch_template,
                    "name": name,
                    "rules": rules,
                    "starting_deadline_seconds": starting_deadline_seconds,
                    "suspend": suspend,
                    "time_zone": time_zone,
                },
                batch_schedule_update_params.BatchScheduleUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=BatchScheduleUpdateResponse,
        )

    async def list(
        self,
        flow_id: str,
        *,
        page: int | Omit = omit,
        page_size: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> BatchScheduleListResponse:
        """Newest first.

        Returns item counts without the saved items.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not flow_id:
            raise ValueError(f"Expected a non-empty value for `flow_id` but received {flow_id!r}")
        return await self._get(
            path_template("/routines/{flow_id}/batch-schedules", flow_id=flow_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "page": page,
                        "page_size": page_size,
                    },
                    batch_schedule_list_params.BatchScheduleListParams,
                ),
            ),
            cast_to=BatchScheduleListResponse,
        )

    async def delete(
        self,
        schedule_id: str,
        *,
        flow_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> None:
        """Stops future occurrences.

        Batches that already started keep running.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not flow_id:
            raise ValueError(f"Expected a non-empty value for `flow_id` but received {flow_id!r}")
        if not schedule_id:
            raise ValueError(f"Expected a non-empty value for `schedule_id` but received {schedule_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._delete(
            path_template(
                "/routines/{flow_id}/batch-schedules/{schedule_id}", flow_id=flow_id, schedule_id=schedule_id
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=NoneType,
        )


class BatchSchedulesResourceWithRawResponse:
    def __init__(self, batch_schedules: BatchSchedulesResource) -> None:
        self._batch_schedules = batch_schedules

        self.create = to_raw_response_wrapper(
            batch_schedules.create,
        )
        self.retrieve = to_raw_response_wrapper(
            batch_schedules.retrieve,
        )
        self.update = to_raw_response_wrapper(
            batch_schedules.update,
        )
        self.list = to_raw_response_wrapper(
            batch_schedules.list,
        )
        self.delete = to_raw_response_wrapper(
            batch_schedules.delete,
        )

    @cached_property
    def occurrences(self) -> OccurrencesResourceWithRawResponse:
        return OccurrencesResourceWithRawResponse(self._batch_schedules.occurrences)


class AsyncBatchSchedulesResourceWithRawResponse:
    def __init__(self, batch_schedules: AsyncBatchSchedulesResource) -> None:
        self._batch_schedules = batch_schedules

        self.create = async_to_raw_response_wrapper(
            batch_schedules.create,
        )
        self.retrieve = async_to_raw_response_wrapper(
            batch_schedules.retrieve,
        )
        self.update = async_to_raw_response_wrapper(
            batch_schedules.update,
        )
        self.list = async_to_raw_response_wrapper(
            batch_schedules.list,
        )
        self.delete = async_to_raw_response_wrapper(
            batch_schedules.delete,
        )

    @cached_property
    def occurrences(self) -> AsyncOccurrencesResourceWithRawResponse:
        return AsyncOccurrencesResourceWithRawResponse(self._batch_schedules.occurrences)


class BatchSchedulesResourceWithStreamingResponse:
    def __init__(self, batch_schedules: BatchSchedulesResource) -> None:
        self._batch_schedules = batch_schedules

        self.create = to_streamed_response_wrapper(
            batch_schedules.create,
        )
        self.retrieve = to_streamed_response_wrapper(
            batch_schedules.retrieve,
        )
        self.update = to_streamed_response_wrapper(
            batch_schedules.update,
        )
        self.list = to_streamed_response_wrapper(
            batch_schedules.list,
        )
        self.delete = to_streamed_response_wrapper(
            batch_schedules.delete,
        )

    @cached_property
    def occurrences(self) -> OccurrencesResourceWithStreamingResponse:
        return OccurrencesResourceWithStreamingResponse(self._batch_schedules.occurrences)


class AsyncBatchSchedulesResourceWithStreamingResponse:
    def __init__(self, batch_schedules: AsyncBatchSchedulesResource) -> None:
        self._batch_schedules = batch_schedules

        self.create = async_to_streamed_response_wrapper(
            batch_schedules.create,
        )
        self.retrieve = async_to_streamed_response_wrapper(
            batch_schedules.retrieve,
        )
        self.update = async_to_streamed_response_wrapper(
            batch_schedules.update,
        )
        self.list = async_to_streamed_response_wrapper(
            batch_schedules.list,
        )
        self.delete = async_to_streamed_response_wrapper(
            batch_schedules.delete,
        )

    @cached_property
    def occurrences(self) -> AsyncOccurrencesResourceWithStreamingResponse:
        return AsyncOccurrencesResourceWithStreamingResponse(self._batch_schedules.occurrences)
