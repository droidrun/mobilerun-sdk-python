# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union, Iterable, Optional
from datetime import datetime
from typing_extensions import Literal

import httpx

from ..._types import Body, Omit, Query, Headers, NotGiven, SequenceNotStr, omit, not_given
from ..._utils import path_template, maybe_transform, async_maybe_transform
from ..._compat import cached_property
from ..._resource import SyncAPIResource, AsyncAPIResource
from ..._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ..._base_client import make_request_options
from ...types.routines import batch_list_params, batch_create_params, batch_update_params, batch_list_items_params
from ..._decoders.jsonl import JSONLDecoder, AsyncJSONLDecoder
from ...types.routines.batch_list_response import BatchListResponse
from ...types.routines.batch_cancel_response import BatchCancelResponse
from ...types.routines.batch_create_response import BatchCreateResponse
from ...types.routines.batch_update_response import BatchUpdateResponse
from ...types.routines.batch_item_with_result import BatchItemWithResult
from ...types.routines.batch_retrieve_response import BatchRetrieveResponse
from ...types.routines.batch_list_items_response import BatchListItemsResponse

__all__ = ["BatchesResource", "AsyncBatchesResource"]


class BatchesResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> BatchesResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/droidrun/mobilerun-sdk-python#accessing-raw-response-data-eg-headers
        """
        return BatchesResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> BatchesResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/droidrun/mobilerun-sdk-python#with_streaming_response
        """
        return BatchesResourceWithStreamingResponse(self)

    def create(
        self,
        flow_id: str,
        *,
        items: Iterable[batch_create_params.Item],
        active_deadline_seconds: Optional[int] | Omit = omit,
        backoff_limit_per_item: int | Omit = omit,
        device_ids: SequenceNotStr[str] | Omit = omit,
        max_failed_items: Optional[int] | Omit = omit,
        parallelism: int | Omit = omit,
        start_at: Union[str, datetime] | Omit = omit,
        suspend: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> BatchCreateResponse:
        """
        Creates a batch: a queue of 1 to 1000 items, each run as one flow execution with
        its own payload on a phone of the pool, at most `parallelism` at a time. A
        failed item is retried up to `backoffLimitPerItem` times; `maxFailedItems` and
        `activeDeadlineSeconds` stop the whole batch. Item payloads are validated like
        the payload of Run now. Supports an optional Idempotency-Key; a replay returns
        the current batch with the original 201 status.

        Args:
          items: The work items. Item `index` is the position in this list; each payload is
              validated like the payload of Run now.

          active_deadline_seconds: Running time after which the batch fails. The clock starts at the first start
              and restarts on resume. Unlimited when omitted or null.

          backoff_limit_per_item: Retries per failed item. Defaults to 0.

          device_ids: The phone pool. Defaults to the devices bound to the flow.

          max_failed_items: The batch fails once more items than this have failed (0 stops at the first
              failed item). Unlimited when omitted or null.

          parallelism: Items running at once, 1 to the pool size. Defaults to the pool size.

          start_at: RFC 3339 time with an offset, at most 30 days ahead. A time in the past starts
              the batch now.

          suspend: Create the batch suspended; resume it with PATCH.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not flow_id:
            raise ValueError(f"Expected a non-empty value for `flow_id` but received {flow_id!r}")
        return self._post(
            path_template("/routines/{flow_id}/batches", flow_id=flow_id),
            body=maybe_transform(
                {
                    "items": items,
                    "active_deadline_seconds": active_deadline_seconds,
                    "backoff_limit_per_item": backoff_limit_per_item,
                    "device_ids": device_ids,
                    "max_failed_items": max_failed_items,
                    "parallelism": parallelism,
                    "start_at": start_at,
                    "suspend": suspend,
                },
                batch_create_params.BatchCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=BatchCreateResponse,
        )

    def retrieve(
        self,
        batch_id: str,
        *,
        flow_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> BatchRetrieveResponse:
        """
        Get a batch

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not flow_id:
            raise ValueError(f"Expected a non-empty value for `flow_id` but received {flow_id!r}")
        if not batch_id:
            raise ValueError(f"Expected a non-empty value for `batch_id` but received {batch_id!r}")
        return self._get(
            path_template("/routines/{flow_id}/batches/{batch_id}", flow_id=flow_id, batch_id=batch_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=BatchRetrieveResponse,
        )

    def update(
        self,
        batch_id: str,
        *,
        flow_id: str,
        suspend: bool,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> BatchUpdateResponse:
        """
        Suspending stops new items and cancels the running attempts without using a
        retry; resuming continues and restarts the deadline clock.

        Args:
          suspend: true suspends the batch, false resumes it.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not flow_id:
            raise ValueError(f"Expected a non-empty value for `flow_id` but received {flow_id!r}")
        if not batch_id:
            raise ValueError(f"Expected a non-empty value for `batch_id` but received {batch_id!r}")
        return self._patch(
            path_template("/routines/{flow_id}/batches/{batch_id}", flow_id=flow_id, batch_id=batch_id),
            body=maybe_transform({"suspend": suspend}, batch_update_params.BatchUpdateParams),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=BatchUpdateResponse,
        )

    def list(
        self,
        flow_id: str,
        *,
        page: int | Omit = omit,
        page_size: int | Omit = omit,
        schedule_id: str | Omit = omit,
        status: Literal["pending", "running", "suspended", "succeeded", "failed", "cancelled"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> BatchListResponse:
        """Newest first.

        Filter with `status`.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not flow_id:
            raise ValueError(f"Expected a non-empty value for `flow_id` but received {flow_id!r}")
        return self._get(
            path_template("/routines/{flow_id}/batches", flow_id=flow_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "page": page,
                        "page_size": page_size,
                        "schedule_id": schedule_id,
                        "status": status,
                    },
                    batch_list_params.BatchListParams,
                ),
            ),
            cast_to=BatchListResponse,
        )

    def cancel(
        self,
        batch_id: str,
        *,
        flow_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> BatchCancelResponse:
        """Cancels the pending items and the running attempts.

        Cancelling an already
        cancelled batch returns it unchanged.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not flow_id:
            raise ValueError(f"Expected a non-empty value for `flow_id` but received {flow_id!r}")
        if not batch_id:
            raise ValueError(f"Expected a non-empty value for `batch_id` but received {batch_id!r}")
        return self._post(
            path_template("/routines/{flow_id}/batches/{batch_id}/cancel", flow_id=flow_id, batch_id=batch_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=BatchCancelResponse,
        )

    def list_items(
        self,
        batch_id: str,
        *,
        flow_id: str,
        include: Literal["result"] | Omit = omit,
        page: int | Omit = omit,
        page_size: int | Omit = omit,
        status: Literal["pending", "active", "succeeded", "failed", "cancelled"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> BatchListItemsResponse:
        """Ordered by item index.

        Filter with `status`; add current attempt results with
        `include=result`.

        Args:
          include: Add the finished current attempt’s steps and files as `result`; null for
              unfinished items.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not flow_id:
            raise ValueError(f"Expected a non-empty value for `flow_id` but received {flow_id!r}")
        if not batch_id:
            raise ValueError(f"Expected a non-empty value for `batch_id` but received {batch_id!r}")
        return self._get(
            path_template("/routines/{flow_id}/batches/{batch_id}/items", flow_id=flow_id, batch_id=batch_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "include": include,
                        "page": page,
                        "page_size": page_size,
                        "status": status,
                    },
                    batch_list_items_params.BatchListItemsParams,
                ),
            ),
            cast_to=BatchListItemsResponse,
        )

    def results(
        self,
        batch_id: str,
        *,
        flow_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> JSONLDecoder[BatchItemWithResult]:
        """
        Streams one JSON object per item in index order, including unfinished items with
        `result: null`. Only the current attempt is included. Step bodies above 256 KiB
        use a response-cap marker; results above 1 MiB replace every step body with that
        marker and set `result.truncated: true`. If file metadata is unavailable after
        the response has started, the stream ends with an error; retry from the last
        cursor. Results remain available while the batch exists.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not flow_id:
            raise ValueError(f"Expected a non-empty value for `flow_id` but received {flow_id!r}")
        if not batch_id:
            raise ValueError(f"Expected a non-empty value for `batch_id` but received {batch_id!r}")
        extra_headers = {"Accept": "application/x-ndjson", **(extra_headers or {})}
        return self._get(
            path_template("/routines/{flow_id}/batches/{batch_id}/results", flow_id=flow_id, batch_id=batch_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=JSONLDecoder[BatchItemWithResult],
            stream=True,
        )


class AsyncBatchesResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncBatchesResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/droidrun/mobilerun-sdk-python#accessing-raw-response-data-eg-headers
        """
        return AsyncBatchesResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncBatchesResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/droidrun/mobilerun-sdk-python#with_streaming_response
        """
        return AsyncBatchesResourceWithStreamingResponse(self)

    async def create(
        self,
        flow_id: str,
        *,
        items: Iterable[batch_create_params.Item],
        active_deadline_seconds: Optional[int] | Omit = omit,
        backoff_limit_per_item: int | Omit = omit,
        device_ids: SequenceNotStr[str] | Omit = omit,
        max_failed_items: Optional[int] | Omit = omit,
        parallelism: int | Omit = omit,
        start_at: Union[str, datetime] | Omit = omit,
        suspend: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> BatchCreateResponse:
        """
        Creates a batch: a queue of 1 to 1000 items, each run as one flow execution with
        its own payload on a phone of the pool, at most `parallelism` at a time. A
        failed item is retried up to `backoffLimitPerItem` times; `maxFailedItems` and
        `activeDeadlineSeconds` stop the whole batch. Item payloads are validated like
        the payload of Run now. Supports an optional Idempotency-Key; a replay returns
        the current batch with the original 201 status.

        Args:
          items: The work items. Item `index` is the position in this list; each payload is
              validated like the payload of Run now.

          active_deadline_seconds: Running time after which the batch fails. The clock starts at the first start
              and restarts on resume. Unlimited when omitted or null.

          backoff_limit_per_item: Retries per failed item. Defaults to 0.

          device_ids: The phone pool. Defaults to the devices bound to the flow.

          max_failed_items: The batch fails once more items than this have failed (0 stops at the first
              failed item). Unlimited when omitted or null.

          parallelism: Items running at once, 1 to the pool size. Defaults to the pool size.

          start_at: RFC 3339 time with an offset, at most 30 days ahead. A time in the past starts
              the batch now.

          suspend: Create the batch suspended; resume it with PATCH.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not flow_id:
            raise ValueError(f"Expected a non-empty value for `flow_id` but received {flow_id!r}")
        return await self._post(
            path_template("/routines/{flow_id}/batches", flow_id=flow_id),
            body=await async_maybe_transform(
                {
                    "items": items,
                    "active_deadline_seconds": active_deadline_seconds,
                    "backoff_limit_per_item": backoff_limit_per_item,
                    "device_ids": device_ids,
                    "max_failed_items": max_failed_items,
                    "parallelism": parallelism,
                    "start_at": start_at,
                    "suspend": suspend,
                },
                batch_create_params.BatchCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=BatchCreateResponse,
        )

    async def retrieve(
        self,
        batch_id: str,
        *,
        flow_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> BatchRetrieveResponse:
        """
        Get a batch

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not flow_id:
            raise ValueError(f"Expected a non-empty value for `flow_id` but received {flow_id!r}")
        if not batch_id:
            raise ValueError(f"Expected a non-empty value for `batch_id` but received {batch_id!r}")
        return await self._get(
            path_template("/routines/{flow_id}/batches/{batch_id}", flow_id=flow_id, batch_id=batch_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=BatchRetrieveResponse,
        )

    async def update(
        self,
        batch_id: str,
        *,
        flow_id: str,
        suspend: bool,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> BatchUpdateResponse:
        """
        Suspending stops new items and cancels the running attempts without using a
        retry; resuming continues and restarts the deadline clock.

        Args:
          suspend: true suspends the batch, false resumes it.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not flow_id:
            raise ValueError(f"Expected a non-empty value for `flow_id` but received {flow_id!r}")
        if not batch_id:
            raise ValueError(f"Expected a non-empty value for `batch_id` but received {batch_id!r}")
        return await self._patch(
            path_template("/routines/{flow_id}/batches/{batch_id}", flow_id=flow_id, batch_id=batch_id),
            body=await async_maybe_transform({"suspend": suspend}, batch_update_params.BatchUpdateParams),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=BatchUpdateResponse,
        )

    async def list(
        self,
        flow_id: str,
        *,
        page: int | Omit = omit,
        page_size: int | Omit = omit,
        schedule_id: str | Omit = omit,
        status: Literal["pending", "running", "suspended", "succeeded", "failed", "cancelled"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> BatchListResponse:
        """Newest first.

        Filter with `status`.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not flow_id:
            raise ValueError(f"Expected a non-empty value for `flow_id` but received {flow_id!r}")
        return await self._get(
            path_template("/routines/{flow_id}/batches", flow_id=flow_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "page": page,
                        "page_size": page_size,
                        "schedule_id": schedule_id,
                        "status": status,
                    },
                    batch_list_params.BatchListParams,
                ),
            ),
            cast_to=BatchListResponse,
        )

    async def cancel(
        self,
        batch_id: str,
        *,
        flow_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> BatchCancelResponse:
        """Cancels the pending items and the running attempts.

        Cancelling an already
        cancelled batch returns it unchanged.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not flow_id:
            raise ValueError(f"Expected a non-empty value for `flow_id` but received {flow_id!r}")
        if not batch_id:
            raise ValueError(f"Expected a non-empty value for `batch_id` but received {batch_id!r}")
        return await self._post(
            path_template("/routines/{flow_id}/batches/{batch_id}/cancel", flow_id=flow_id, batch_id=batch_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=BatchCancelResponse,
        )

    async def list_items(
        self,
        batch_id: str,
        *,
        flow_id: str,
        include: Literal["result"] | Omit = omit,
        page: int | Omit = omit,
        page_size: int | Omit = omit,
        status: Literal["pending", "active", "succeeded", "failed", "cancelled"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> BatchListItemsResponse:
        """Ordered by item index.

        Filter with `status`; add current attempt results with
        `include=result`.

        Args:
          include: Add the finished current attempt’s steps and files as `result`; null for
              unfinished items.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not flow_id:
            raise ValueError(f"Expected a non-empty value for `flow_id` but received {flow_id!r}")
        if not batch_id:
            raise ValueError(f"Expected a non-empty value for `batch_id` but received {batch_id!r}")
        return await self._get(
            path_template("/routines/{flow_id}/batches/{batch_id}/items", flow_id=flow_id, batch_id=batch_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "include": include,
                        "page": page,
                        "page_size": page_size,
                        "status": status,
                    },
                    batch_list_items_params.BatchListItemsParams,
                ),
            ),
            cast_to=BatchListItemsResponse,
        )

    async def results(
        self,
        batch_id: str,
        *,
        flow_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncJSONLDecoder[BatchItemWithResult]:
        """
        Streams one JSON object per item in index order, including unfinished items with
        `result: null`. Only the current attempt is included. Step bodies above 256 KiB
        use a response-cap marker; results above 1 MiB replace every step body with that
        marker and set `result.truncated: true`. If file metadata is unavailable after
        the response has started, the stream ends with an error; retry from the last
        cursor. Results remain available while the batch exists.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not flow_id:
            raise ValueError(f"Expected a non-empty value for `flow_id` but received {flow_id!r}")
        if not batch_id:
            raise ValueError(f"Expected a non-empty value for `batch_id` but received {batch_id!r}")
        extra_headers = {"Accept": "application/x-ndjson", **(extra_headers or {})}
        return await self._get(
            path_template("/routines/{flow_id}/batches/{batch_id}/results", flow_id=flow_id, batch_id=batch_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=AsyncJSONLDecoder[BatchItemWithResult],
            stream=True,
        )


class BatchesResourceWithRawResponse:
    def __init__(self, batches: BatchesResource) -> None:
        self._batches = batches

        self.create = to_raw_response_wrapper(
            batches.create,
        )
        self.retrieve = to_raw_response_wrapper(
            batches.retrieve,
        )
        self.update = to_raw_response_wrapper(
            batches.update,
        )
        self.list = to_raw_response_wrapper(
            batches.list,
        )
        self.cancel = to_raw_response_wrapper(
            batches.cancel,
        )
        self.list_items = to_raw_response_wrapper(
            batches.list_items,
        )
        self.results = to_raw_response_wrapper(
            batches.results,
        )


class AsyncBatchesResourceWithRawResponse:
    def __init__(self, batches: AsyncBatchesResource) -> None:
        self._batches = batches

        self.create = async_to_raw_response_wrapper(
            batches.create,
        )
        self.retrieve = async_to_raw_response_wrapper(
            batches.retrieve,
        )
        self.update = async_to_raw_response_wrapper(
            batches.update,
        )
        self.list = async_to_raw_response_wrapper(
            batches.list,
        )
        self.cancel = async_to_raw_response_wrapper(
            batches.cancel,
        )
        self.list_items = async_to_raw_response_wrapper(
            batches.list_items,
        )
        self.results = async_to_raw_response_wrapper(
            batches.results,
        )


class BatchesResourceWithStreamingResponse:
    def __init__(self, batches: BatchesResource) -> None:
        self._batches = batches

        self.create = to_streamed_response_wrapper(
            batches.create,
        )
        self.retrieve = to_streamed_response_wrapper(
            batches.retrieve,
        )
        self.update = to_streamed_response_wrapper(
            batches.update,
        )
        self.list = to_streamed_response_wrapper(
            batches.list,
        )
        self.cancel = to_streamed_response_wrapper(
            batches.cancel,
        )
        self.list_items = to_streamed_response_wrapper(
            batches.list_items,
        )
        self.results = to_streamed_response_wrapper(
            batches.results,
        )


class AsyncBatchesResourceWithStreamingResponse:
    def __init__(self, batches: AsyncBatchesResource) -> None:
        self._batches = batches

        self.create = async_to_streamed_response_wrapper(
            batches.create,
        )
        self.retrieve = async_to_streamed_response_wrapper(
            batches.retrieve,
        )
        self.update = async_to_streamed_response_wrapper(
            batches.update,
        )
        self.list = async_to_streamed_response_wrapper(
            batches.list,
        )
        self.cancel = async_to_streamed_response_wrapper(
            batches.cancel,
        )
        self.list_items = async_to_streamed_response_wrapper(
            batches.list_items,
        )
        self.results = async_to_streamed_response_wrapper(
            batches.results,
        )
