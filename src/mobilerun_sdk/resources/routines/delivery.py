# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List, Optional
from typing_extensions import Literal

import httpx

from ..._types import Body, Omit, Query, Headers, NotGiven, omit, not_given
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
from ...types.routines import delivery_update_params
from ...types.routines.delivery_update_response import DeliveryUpdateResponse
from ...types.routines.delivery_options_response import DeliveryOptionsResponse
from ...types.routines.delivery_retrieve_response import DeliveryRetrieveResponse

__all__ = ["DeliveryResource", "AsyncDeliveryResource"]


class DeliveryResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> DeliveryResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/droidrun/mobilerun-sdk-python#accessing-raw-response-data-eg-headers
        """
        return DeliveryResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> DeliveryResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/droidrun/mobilerun-sdk-python#with_streaming_response
        """
        return DeliveryResourceWithStreamingResponse(self)

    def retrieve(
        self,
        flow_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> DeliveryRetrieveResponse:
        """
        Return the routine's global run rule: where a run delivers its artifacts, which
        kinds (output, screenshot, recording, log), their formats, storage and
        retention. `data` is null when the routine delivers nothing. The allowed values
        are listed by GET /flows/{flowId}/delivery-options. Returns 404 if the flow does
        not exist.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not flow_id:
            raise ValueError(f"Expected a non-empty value for `flow_id` but received {flow_id!r}")
        return self._get(
            path_template("/routines/{flow_id}/delivery", flow_id=flow_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=DeliveryRetrieveResponse,
        )

    def update(
        self,
        flow_id: str,
        *,
        destination: Optional[Literal["mobilerun", "one_drive", "google_drive"]] | Omit = omit,
        folder: Optional[str] | Omit = omit,
        formats: List[Literal["files", "zip"]] | Omit = omit,
        include: List[Literal["output", "screenshot", "recording", "log"]] | Omit = omit,
        recording_filename: Optional[str] | Omit = omit,
        retention: delivery_update_params.Retention | Omit = omit,
        storage: Literal["copy", "link"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> DeliveryUpdateResponse:
        """
        Partially update the routine's global run rule; omitted fields keep their value
        and arrays are replaced as a whole. `destination` is required while delivery is
        off, and `destination: null` switches delivery off, including the run log.
        Values the destination does not accept (see GET
        /flows/{flowId}/delivery-options) are refused with `delivery_invalid`, like the
        `delivery` field of PATCH /flows/{flowId}, which maps onto the same rule.
        Returns 404 if the flow does not exist.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not flow_id:
            raise ValueError(f"Expected a non-empty value for `flow_id` but received {flow_id!r}")
        return self._patch(
            path_template("/routines/{flow_id}/delivery", flow_id=flow_id),
            body=maybe_transform(
                {
                    "destination": destination,
                    "folder": folder,
                    "formats": formats,
                    "include": include,
                    "recording_filename": recording_filename,
                    "retention": retention,
                    "storage": storage,
                },
                delivery_update_params.DeliveryUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=DeliveryUpdateResponse,
        )

    def options(
        self,
        flow_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> DeliveryOptionsResponse:
        """
        Return the recording/delivery readiness for a flow (recording mode, whether
        delivery can include the recording, whether a files.upload action exists, the
        first direct OneDrive/Google Drive upload step if any) plus, per destination,
        whether the flow owner has an active connection. Returns 404 if the flow does
        not exist.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not flow_id:
            raise ValueError(f"Expected a non-empty value for `flow_id` but received {flow_id!r}")
        return self._get(
            path_template("/routines/{flow_id}/delivery-options", flow_id=flow_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=DeliveryOptionsResponse,
        )


class AsyncDeliveryResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncDeliveryResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/droidrun/mobilerun-sdk-python#accessing-raw-response-data-eg-headers
        """
        return AsyncDeliveryResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncDeliveryResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/droidrun/mobilerun-sdk-python#with_streaming_response
        """
        return AsyncDeliveryResourceWithStreamingResponse(self)

    async def retrieve(
        self,
        flow_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> DeliveryRetrieveResponse:
        """
        Return the routine's global run rule: where a run delivers its artifacts, which
        kinds (output, screenshot, recording, log), their formats, storage and
        retention. `data` is null when the routine delivers nothing. The allowed values
        are listed by GET /flows/{flowId}/delivery-options. Returns 404 if the flow does
        not exist.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not flow_id:
            raise ValueError(f"Expected a non-empty value for `flow_id` but received {flow_id!r}")
        return await self._get(
            path_template("/routines/{flow_id}/delivery", flow_id=flow_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=DeliveryRetrieveResponse,
        )

    async def update(
        self,
        flow_id: str,
        *,
        destination: Optional[Literal["mobilerun", "one_drive", "google_drive"]] | Omit = omit,
        folder: Optional[str] | Omit = omit,
        formats: List[Literal["files", "zip"]] | Omit = omit,
        include: List[Literal["output", "screenshot", "recording", "log"]] | Omit = omit,
        recording_filename: Optional[str] | Omit = omit,
        retention: delivery_update_params.Retention | Omit = omit,
        storage: Literal["copy", "link"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> DeliveryUpdateResponse:
        """
        Partially update the routine's global run rule; omitted fields keep their value
        and arrays are replaced as a whole. `destination` is required while delivery is
        off, and `destination: null` switches delivery off, including the run log.
        Values the destination does not accept (see GET
        /flows/{flowId}/delivery-options) are refused with `delivery_invalid`, like the
        `delivery` field of PATCH /flows/{flowId}, which maps onto the same rule.
        Returns 404 if the flow does not exist.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not flow_id:
            raise ValueError(f"Expected a non-empty value for `flow_id` but received {flow_id!r}")
        return await self._patch(
            path_template("/routines/{flow_id}/delivery", flow_id=flow_id),
            body=await async_maybe_transform(
                {
                    "destination": destination,
                    "folder": folder,
                    "formats": formats,
                    "include": include,
                    "recording_filename": recording_filename,
                    "retention": retention,
                    "storage": storage,
                },
                delivery_update_params.DeliveryUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=DeliveryUpdateResponse,
        )

    async def options(
        self,
        flow_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> DeliveryOptionsResponse:
        """
        Return the recording/delivery readiness for a flow (recording mode, whether
        delivery can include the recording, whether a files.upload action exists, the
        first direct OneDrive/Google Drive upload step if any) plus, per destination,
        whether the flow owner has an active connection. Returns 404 if the flow does
        not exist.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not flow_id:
            raise ValueError(f"Expected a non-empty value for `flow_id` but received {flow_id!r}")
        return await self._get(
            path_template("/routines/{flow_id}/delivery-options", flow_id=flow_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=DeliveryOptionsResponse,
        )


class DeliveryResourceWithRawResponse:
    def __init__(self, delivery: DeliveryResource) -> None:
        self._delivery = delivery

        self.retrieve = to_raw_response_wrapper(
            delivery.retrieve,
        )
        self.update = to_raw_response_wrapper(
            delivery.update,
        )
        self.options = to_raw_response_wrapper(
            delivery.options,
        )


class AsyncDeliveryResourceWithRawResponse:
    def __init__(self, delivery: AsyncDeliveryResource) -> None:
        self._delivery = delivery

        self.retrieve = async_to_raw_response_wrapper(
            delivery.retrieve,
        )
        self.update = async_to_raw_response_wrapper(
            delivery.update,
        )
        self.options = async_to_raw_response_wrapper(
            delivery.options,
        )


class DeliveryResourceWithStreamingResponse:
    def __init__(self, delivery: DeliveryResource) -> None:
        self._delivery = delivery

        self.retrieve = to_streamed_response_wrapper(
            delivery.retrieve,
        )
        self.update = to_streamed_response_wrapper(
            delivery.update,
        )
        self.options = to_streamed_response_wrapper(
            delivery.options,
        )


class AsyncDeliveryResourceWithStreamingResponse:
    def __init__(self, delivery: AsyncDeliveryResource) -> None:
        self._delivery = delivery

        self.retrieve = async_to_streamed_response_wrapper(
            delivery.retrieve,
        )
        self.update = async_to_streamed_response_wrapper(
            delivery.update,
        )
        self.options = async_to_streamed_response_wrapper(
            delivery.options,
        )
