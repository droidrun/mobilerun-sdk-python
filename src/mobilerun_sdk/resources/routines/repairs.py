# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import httpx

from ..._types import Body, Query, Headers, NotGiven, not_given
from ..._utils import path_template
from ..._compat import cached_property
from ..._resource import SyncAPIResource, AsyncAPIResource
from ..._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ..._base_client import make_request_options
from ...types.routines.repair_list_response import RepairListResponse
from ...types.routines.repair_retrieve_response import RepairRetrieveResponse

__all__ = ["RepairsResource", "AsyncRepairsResource"]


class RepairsResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> RepairsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/droidrun/mobilerun-sdk-python#accessing-raw-response-data-eg-headers
        """
        return RepairsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> RepairsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/droidrun/mobilerun-sdk-python#with_streaming_response
        """
        return RepairsResourceWithStreamingResponse(self)

    def retrieve(
        self,
        episode_id: str,
        *,
        flow_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> RepairRetrieveResponse:
        """
        Get a self-healing repair episode

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not flow_id:
            raise ValueError(f"Expected a non-empty value for `flow_id` but received {flow_id!r}")
        if not episode_id:
            raise ValueError(f"Expected a non-empty value for `episode_id` but received {episode_id!r}")
        return self._get(
            path_template("/routines/{flow_id}/repairs/{episode_id}", flow_id=flow_id, episode_id=episode_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=RepairRetrieveResponse,
        )

    def list(
        self,
        flow_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> RepairListResponse:
        """
        List self-healing repair episodes

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not flow_id:
            raise ValueError(f"Expected a non-empty value for `flow_id` but received {flow_id!r}")
        return self._get(
            path_template("/routines/{flow_id}/repairs", flow_id=flow_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=RepairListResponse,
        )


class AsyncRepairsResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncRepairsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/droidrun/mobilerun-sdk-python#accessing-raw-response-data-eg-headers
        """
        return AsyncRepairsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncRepairsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/droidrun/mobilerun-sdk-python#with_streaming_response
        """
        return AsyncRepairsResourceWithStreamingResponse(self)

    async def retrieve(
        self,
        episode_id: str,
        *,
        flow_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> RepairRetrieveResponse:
        """
        Get a self-healing repair episode

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not flow_id:
            raise ValueError(f"Expected a non-empty value for `flow_id` but received {flow_id!r}")
        if not episode_id:
            raise ValueError(f"Expected a non-empty value for `episode_id` but received {episode_id!r}")
        return await self._get(
            path_template("/routines/{flow_id}/repairs/{episode_id}", flow_id=flow_id, episode_id=episode_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=RepairRetrieveResponse,
        )

    async def list(
        self,
        flow_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> RepairListResponse:
        """
        List self-healing repair episodes

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not flow_id:
            raise ValueError(f"Expected a non-empty value for `flow_id` but received {flow_id!r}")
        return await self._get(
            path_template("/routines/{flow_id}/repairs", flow_id=flow_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=RepairListResponse,
        )


class RepairsResourceWithRawResponse:
    def __init__(self, repairs: RepairsResource) -> None:
        self._repairs = repairs

        self.retrieve = to_raw_response_wrapper(
            repairs.retrieve,
        )
        self.list = to_raw_response_wrapper(
            repairs.list,
        )


class AsyncRepairsResourceWithRawResponse:
    def __init__(self, repairs: AsyncRepairsResource) -> None:
        self._repairs = repairs

        self.retrieve = async_to_raw_response_wrapper(
            repairs.retrieve,
        )
        self.list = async_to_raw_response_wrapper(
            repairs.list,
        )


class RepairsResourceWithStreamingResponse:
    def __init__(self, repairs: RepairsResource) -> None:
        self._repairs = repairs

        self.retrieve = to_streamed_response_wrapper(
            repairs.retrieve,
        )
        self.list = to_streamed_response_wrapper(
            repairs.list,
        )


class AsyncRepairsResourceWithStreamingResponse:
    def __init__(self, repairs: AsyncRepairsResource) -> None:
        self._repairs = repairs

        self.retrieve = async_to_streamed_response_wrapper(
            repairs.retrieve,
        )
        self.list = async_to_streamed_response_wrapper(
            repairs.list,
        )
