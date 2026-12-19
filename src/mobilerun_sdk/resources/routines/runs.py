# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List, Union
from datetime import datetime
from typing_extensions import Literal

import httpx

from ..._types import Body, Omit, Query, Headers, NoneType, NotGiven, SequenceNotStr, omit, not_given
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
from ...types.routines import run_list_params, run_metrics_params, run_retrieve_params
from ...types.routines.run_list_response import RunListResponse
from ...types.routines.run_abort_response import RunAbortResponse
from ...types.routines.run_metrics_response import RunMetricsResponse
from ...types.routines.run_retrieve_response import RunRetrieveResponse

__all__ = ["RunsResource", "AsyncRunsResource"]


class RunsResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> RunsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/droidrun/mobilerun-sdk-python#accessing-raw-response-data-eg-headers
        """
        return RunsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> RunsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/droidrun/mobilerun-sdk-python#with_streaming_response
        """
        return RunsResourceWithStreamingResponse(self)

    def retrieve(
        self,
        execution_id: str,
        *,
        include: Literal["input"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> RunRetrieveResponse:
        """
        Fetch a single flow execution by its ID, including its status, kind, result or
        error, and start/finish timestamps. Add `include=input` to get what each step
        ran with. Returns 404 if no execution matches.

        Args:
          include: Extra data to add to each step of `result.steps` (loop children included).
              `input` adds a field `input` per step: what the step ran with, resolved after
              templating and without values the platform adds (ids, session and idempotency
              keys, script state). For sandbox steps, nested `input` is the effective input
              when available, otherwise the submitted input. The value is the input object, a
              marker `{ "notRecorded": "too_large" | "invalid" | "unavailable" }` (`too_large`
              adds `bytes`) when it could not be stored or exceeds 64 KiB, or null for a step
              without a recorded input, such as a run from before inputs were stored. Secrets
              are redacted before storing, best effort and by key name only: a value is
              replaced with `[REDACTED]` at any depth when its key, read as words
              (`clientSecret`, `x-auth-token`), contains `password`, `passwd`, `passphrase`,
              `secret`, `token`, `authorization`, `cookie`, `credential`, `signature`,
              `api key`, `private key`, `client key` or `card number`, or is exactly `pwd`,
              `otp`, `totp`, `pin`, `cvv` or `cvc`. `Bearer`, `Basic` and `Token`
              authorization values in strings are masked too. Secrets inside other strings
              (for example agent prompts) or under other key names are not detected. The
              content of file uploads is never stored, only its size, encoding and type.
              Without `include` the response has no `input` fields.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not execution_id:
            raise ValueError(f"Expected a non-empty value for `execution_id` but received {execution_id!r}")
        return self._get(
            path_template("/routines/runs/{execution_id}", execution_id=execution_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform({"include": include}, run_retrieve_params.RunRetrieveParams),
            ),
            cast_to=RunRetrieveResponse,
        )

    def list(
        self,
        *,
        agent_id: SequenceNotStr[str] | Omit = omit,
        batch_id: str | Omit = omit,
        flow_id: SequenceNotStr[str] | Omit = omit,
        from_: Union[str, datetime, None] | Omit = omit,
        invocation_id: str | Omit = omit,
        kind: List[Literal["live", "dry_run", "verification"]] | Omit = omit,
        order_by: Literal["startedAt", "finishedAt", "status"] | Omit = omit,
        order_by_direction: Literal["asc", "desc"] | Omit = omit,
        page: int | Omit = omit,
        page_size: int | Omit = omit,
        per_flow: int | Omit = omit,
        search: str | Omit = omit,
        status: Literal["pending", "running", "success", "failed", "cancelled", "skipped", "invalid"] | Omit = omit,
        to: Union[str, datetime, None] | Omit = omit,
        trigger_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> RunListResponse:
        """Return a paginated history of flow executions.

        Supports filtering by `flowId`
        (one or more flows), `agentId`, `triggerId`, `invocationId` (the client/verify
        key), `status`, `kind` (one or more execution kinds), and a `from`/`to` time
        range, plus free-text `search` and ordering by startedAt, finishedAt, or status.
        With `perFlow` the newest executions of each listed flow come back in one read
        without pagination (one page: `page` 1, `total` equals the item count).

        Args:
          agent_id: Only include executions of flows currently assigned to these agents.
              Comma-separated, at most 100.

          batch_id: Only include executions of this flow batch.

          flow_id: Only include executions of these flows. Comma-separated, at most 100.

          kind: Only include these execution kinds. Omit to include all kinds. Comma-separated,
              at most 100.

          page: Page number, starting at 1. Not allowed with `perFlow`.

          page_size: Items per page. Not allowed with `perFlow`.

          per_flow: Return the newest `perFlow` executions of each flow in `flowId` (1 to 50) in one
              read, flows in request order, newest first within a flow, without pagination.
              Requires `flowId`; only `flowId`, `kind` and `status` may be combined with it. A
              sparse `kind` or `status` filter may scan a flow's history.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get(
            "/routines/runs",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "agent_id": agent_id,
                        "batch_id": batch_id,
                        "flow_id": flow_id,
                        "from_": from_,
                        "invocation_id": invocation_id,
                        "kind": kind,
                        "order_by": order_by,
                        "order_by_direction": order_by_direction,
                        "page": page,
                        "page_size": page_size,
                        "per_flow": per_flow,
                        "search": search,
                        "status": status,
                        "to": to,
                        "trigger_id": trigger_id,
                    },
                    run_list_params.RunListParams,
                ),
            ),
            cast_to=RunListResponse,
        )

    def abort(
        self,
        execution_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> RunAbortResponse:
        """Stops the execution between steps and marks it cancelled.

        Idempotent-ish:
        already-terminal executions return 409.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not execution_id:
            raise ValueError(f"Expected a non-empty value for `execution_id` but received {execution_id!r}")
        return self._post(
            path_template("/routines/runs/{execution_id}/abort", execution_id=execution_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=RunAbortResponse,
        )

    def metrics(
        self,
        *,
        flow_id: str | Omit = omit,
        from_: Union[str, datetime, None] | Omit = omit,
        to: Union[str, datetime, None] | Omit = omit,
        trigger_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> RunMetricsResponse:
        """
        Return aggregate execution metrics — total count, counts by status, average
        duration, and the last execution time. Can be scoped by `flowId` (one or more
        flows), `agentId`, `triggerId`, and a `from`/`to` time range.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get(
            "/routines/runs/metrics",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "flow_id": flow_id,
                        "from_": from_,
                        "to": to,
                        "trigger_id": trigger_id,
                    },
                    run_metrics_params.RunMetricsParams,
                ),
            ),
            cast_to=RunMetricsResponse,
        )

    def screenshot(
        self,
        screenshot_id: str,
        *,
        execution_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        Redirects (302) to a freshly signed, time-limited image URL for a screenshot
        captured during this execution. Owner-gated: 404 if the execution or the
        screenshot does not belong to the caller.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not execution_id:
            raise ValueError(f"Expected a non-empty value for `execution_id` but received {execution_id!r}")
        if not screenshot_id:
            raise ValueError(f"Expected a non-empty value for `screenshot_id` but received {screenshot_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._get(
            path_template(
                "/routines/runs/{execution_id}/screenshots/{screenshot_id}",
                execution_id=execution_id,
                screenshot_id=screenshot_id,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )


class AsyncRunsResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncRunsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/droidrun/mobilerun-sdk-python#accessing-raw-response-data-eg-headers
        """
        return AsyncRunsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncRunsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/droidrun/mobilerun-sdk-python#with_streaming_response
        """
        return AsyncRunsResourceWithStreamingResponse(self)

    async def retrieve(
        self,
        execution_id: str,
        *,
        include: Literal["input"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> RunRetrieveResponse:
        """
        Fetch a single flow execution by its ID, including its status, kind, result or
        error, and start/finish timestamps. Add `include=input` to get what each step
        ran with. Returns 404 if no execution matches.

        Args:
          include: Extra data to add to each step of `result.steps` (loop children included).
              `input` adds a field `input` per step: what the step ran with, resolved after
              templating and without values the platform adds (ids, session and idempotency
              keys, script state). For sandbox steps, nested `input` is the effective input
              when available, otherwise the submitted input. The value is the input object, a
              marker `{ "notRecorded": "too_large" | "invalid" | "unavailable" }` (`too_large`
              adds `bytes`) when it could not be stored or exceeds 64 KiB, or null for a step
              without a recorded input, such as a run from before inputs were stored. Secrets
              are redacted before storing, best effort and by key name only: a value is
              replaced with `[REDACTED]` at any depth when its key, read as words
              (`clientSecret`, `x-auth-token`), contains `password`, `passwd`, `passphrase`,
              `secret`, `token`, `authorization`, `cookie`, `credential`, `signature`,
              `api key`, `private key`, `client key` or `card number`, or is exactly `pwd`,
              `otp`, `totp`, `pin`, `cvv` or `cvc`. `Bearer`, `Basic` and `Token`
              authorization values in strings are masked too. Secrets inside other strings
              (for example agent prompts) or under other key names are not detected. The
              content of file uploads is never stored, only its size, encoding and type.
              Without `include` the response has no `input` fields.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not execution_id:
            raise ValueError(f"Expected a non-empty value for `execution_id` but received {execution_id!r}")
        return await self._get(
            path_template("/routines/runs/{execution_id}", execution_id=execution_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform({"include": include}, run_retrieve_params.RunRetrieveParams),
            ),
            cast_to=RunRetrieveResponse,
        )

    async def list(
        self,
        *,
        agent_id: SequenceNotStr[str] | Omit = omit,
        batch_id: str | Omit = omit,
        flow_id: SequenceNotStr[str] | Omit = omit,
        from_: Union[str, datetime, None] | Omit = omit,
        invocation_id: str | Omit = omit,
        kind: List[Literal["live", "dry_run", "verification"]] | Omit = omit,
        order_by: Literal["startedAt", "finishedAt", "status"] | Omit = omit,
        order_by_direction: Literal["asc", "desc"] | Omit = omit,
        page: int | Omit = omit,
        page_size: int | Omit = omit,
        per_flow: int | Omit = omit,
        search: str | Omit = omit,
        status: Literal["pending", "running", "success", "failed", "cancelled", "skipped", "invalid"] | Omit = omit,
        to: Union[str, datetime, None] | Omit = omit,
        trigger_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> RunListResponse:
        """Return a paginated history of flow executions.

        Supports filtering by `flowId`
        (one or more flows), `agentId`, `triggerId`, `invocationId` (the client/verify
        key), `status`, `kind` (one or more execution kinds), and a `from`/`to` time
        range, plus free-text `search` and ordering by startedAt, finishedAt, or status.
        With `perFlow` the newest executions of each listed flow come back in one read
        without pagination (one page: `page` 1, `total` equals the item count).

        Args:
          agent_id: Only include executions of flows currently assigned to these agents.
              Comma-separated, at most 100.

          batch_id: Only include executions of this flow batch.

          flow_id: Only include executions of these flows. Comma-separated, at most 100.

          kind: Only include these execution kinds. Omit to include all kinds. Comma-separated,
              at most 100.

          page: Page number, starting at 1. Not allowed with `perFlow`.

          page_size: Items per page. Not allowed with `perFlow`.

          per_flow: Return the newest `perFlow` executions of each flow in `flowId` (1 to 50) in one
              read, flows in request order, newest first within a flow, without pagination.
              Requires `flowId`; only `flowId`, `kind` and `status` may be combined with it. A
              sparse `kind` or `status` filter may scan a flow's history.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._get(
            "/routines/runs",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "agent_id": agent_id,
                        "batch_id": batch_id,
                        "flow_id": flow_id,
                        "from_": from_,
                        "invocation_id": invocation_id,
                        "kind": kind,
                        "order_by": order_by,
                        "order_by_direction": order_by_direction,
                        "page": page,
                        "page_size": page_size,
                        "per_flow": per_flow,
                        "search": search,
                        "status": status,
                        "to": to,
                        "trigger_id": trigger_id,
                    },
                    run_list_params.RunListParams,
                ),
            ),
            cast_to=RunListResponse,
        )

    async def abort(
        self,
        execution_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> RunAbortResponse:
        """Stops the execution between steps and marks it cancelled.

        Idempotent-ish:
        already-terminal executions return 409.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not execution_id:
            raise ValueError(f"Expected a non-empty value for `execution_id` but received {execution_id!r}")
        return await self._post(
            path_template("/routines/runs/{execution_id}/abort", execution_id=execution_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=RunAbortResponse,
        )

    async def metrics(
        self,
        *,
        flow_id: str | Omit = omit,
        from_: Union[str, datetime, None] | Omit = omit,
        to: Union[str, datetime, None] | Omit = omit,
        trigger_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> RunMetricsResponse:
        """
        Return aggregate execution metrics — total count, counts by status, average
        duration, and the last execution time. Can be scoped by `flowId` (one or more
        flows), `agentId`, `triggerId`, and a `from`/`to` time range.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._get(
            "/routines/runs/metrics",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "flow_id": flow_id,
                        "from_": from_,
                        "to": to,
                        "trigger_id": trigger_id,
                    },
                    run_metrics_params.RunMetricsParams,
                ),
            ),
            cast_to=RunMetricsResponse,
        )

    async def screenshot(
        self,
        screenshot_id: str,
        *,
        execution_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        Redirects (302) to a freshly signed, time-limited image URL for a screenshot
        captured during this execution. Owner-gated: 404 if the execution or the
        screenshot does not belong to the caller.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not execution_id:
            raise ValueError(f"Expected a non-empty value for `execution_id` but received {execution_id!r}")
        if not screenshot_id:
            raise ValueError(f"Expected a non-empty value for `screenshot_id` but received {screenshot_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._get(
            path_template(
                "/routines/runs/{execution_id}/screenshots/{screenshot_id}",
                execution_id=execution_id,
                screenshot_id=screenshot_id,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )


class RunsResourceWithRawResponse:
    def __init__(self, runs: RunsResource) -> None:
        self._runs = runs

        self.retrieve = to_raw_response_wrapper(
            runs.retrieve,
        )
        self.list = to_raw_response_wrapper(
            runs.list,
        )
        self.abort = to_raw_response_wrapper(
            runs.abort,
        )
        self.metrics = to_raw_response_wrapper(
            runs.metrics,
        )
        self.screenshot = to_raw_response_wrapper(
            runs.screenshot,
        )


class AsyncRunsResourceWithRawResponse:
    def __init__(self, runs: AsyncRunsResource) -> None:
        self._runs = runs

        self.retrieve = async_to_raw_response_wrapper(
            runs.retrieve,
        )
        self.list = async_to_raw_response_wrapper(
            runs.list,
        )
        self.abort = async_to_raw_response_wrapper(
            runs.abort,
        )
        self.metrics = async_to_raw_response_wrapper(
            runs.metrics,
        )
        self.screenshot = async_to_raw_response_wrapper(
            runs.screenshot,
        )


class RunsResourceWithStreamingResponse:
    def __init__(self, runs: RunsResource) -> None:
        self._runs = runs

        self.retrieve = to_streamed_response_wrapper(
            runs.retrieve,
        )
        self.list = to_streamed_response_wrapper(
            runs.list,
        )
        self.abort = to_streamed_response_wrapper(
            runs.abort,
        )
        self.metrics = to_streamed_response_wrapper(
            runs.metrics,
        )
        self.screenshot = to_streamed_response_wrapper(
            runs.screenshot,
        )


class AsyncRunsResourceWithStreamingResponse:
    def __init__(self, runs: AsyncRunsResource) -> None:
        self._runs = runs

        self.retrieve = async_to_streamed_response_wrapper(
            runs.retrieve,
        )
        self.list = async_to_streamed_response_wrapper(
            runs.list,
        )
        self.abort = async_to_streamed_response_wrapper(
            runs.abort,
        )
        self.metrics = async_to_streamed_response_wrapper(
            runs.metrics,
        )
        self.screenshot = async_to_streamed_response_wrapper(
            runs.screenshot,
        )
