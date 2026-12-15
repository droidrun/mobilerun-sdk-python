# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional

import httpx

from ..._types import Body, Query, Headers, NotGiven, not_given
from ..._utils import maybe_transform, async_maybe_transform
from ..._compat import cached_property
from ..._resource import SyncAPIResource, AsyncAPIResource
from ..._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ..._base_client import make_request_options
from ...types.devices import idle_timeout_update_params
from ...types.devices.idle_timeout_update_response import IdleTimeoutUpdateResponse
from ...types.devices.idle_timeout_retrieve_response import IdleTimeoutRetrieveResponse

__all__ = ["IdleTimeoutResource", "AsyncIdleTimeoutResource"]


class IdleTimeoutResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> IdleTimeoutResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/droidrun/mobilerun-sdk-python#accessing-raw-response-data-eg-headers
        """
        return IdleTimeoutResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> IdleTimeoutResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/droidrun/mobilerun-sdk-python#with_streaming_response
        """
        return IdleTimeoutResourceWithStreamingResponse(self)

    def retrieve(
        self,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> IdleTimeoutRetrieveResponse:
        """
        Returns the workspace's idle timeout for pay-as-you-go devices that have no idle
        setting of their own: `minutes` is `0` (auto-stop off), 5 to 240, or `null` when
        the workspace has none and the platform default applies. `defaultMinutes` is the
        platform default (`0` = none). A device's own setting always wins over the
        workspace setting.
        """
        return self._get(
            "/devices/idle-timeout",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=IdleTimeoutRetrieveResponse,
        )

    def update(
        self,
        *,
        minutes: Optional[int],
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> IdleTimeoutUpdateResponse:
        """
        Sets the idle timeout for all pay-as-you-go devices of the workspace that have
        no idle setting of their own, including devices created later. `minutes` between
        5 and 240 sets a custom timeout; `0` turns auto-stop off for them; `null`
        removes the workspace setting, so the platform default applies again. Other
        values return 422. A device's own setting (PUT /devices/{deviceId}/idle-timeout)
        always wins. Devices whose timer is on after the change start counting idleness
        afresh, so none is stopped because of time idle before the change.

        Args:
          minutes: Minutes without client activity after which pay-as-you-go devices of the
              workspace without their own idle setting are stopped automatically: 5 to 240
              sets a custom timeout, 0 turns auto-stop off for them, null removes the
              workspace setting so the platform default applies again (if any). 1 to 4 are
              rejected.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        return self._put(
            "/devices/idle-timeout",
            body=maybe_transform({"minutes": minutes}, idle_timeout_update_params.IdleTimeoutUpdateParams),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=IdleTimeoutUpdateResponse,
        )


class AsyncIdleTimeoutResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncIdleTimeoutResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/droidrun/mobilerun-sdk-python#accessing-raw-response-data-eg-headers
        """
        return AsyncIdleTimeoutResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncIdleTimeoutResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/droidrun/mobilerun-sdk-python#with_streaming_response
        """
        return AsyncIdleTimeoutResourceWithStreamingResponse(self)

    async def retrieve(
        self,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> IdleTimeoutRetrieveResponse:
        """
        Returns the workspace's idle timeout for pay-as-you-go devices that have no idle
        setting of their own: `minutes` is `0` (auto-stop off), 5 to 240, or `null` when
        the workspace has none and the platform default applies. `defaultMinutes` is the
        platform default (`0` = none). A device's own setting always wins over the
        workspace setting.
        """
        return await self._get(
            "/devices/idle-timeout",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=IdleTimeoutRetrieveResponse,
        )

    async def update(
        self,
        *,
        minutes: Optional[int],
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> IdleTimeoutUpdateResponse:
        """
        Sets the idle timeout for all pay-as-you-go devices of the workspace that have
        no idle setting of their own, including devices created later. `minutes` between
        5 and 240 sets a custom timeout; `0` turns auto-stop off for them; `null`
        removes the workspace setting, so the platform default applies again. Other
        values return 422. A device's own setting (PUT /devices/{deviceId}/idle-timeout)
        always wins. Devices whose timer is on after the change start counting idleness
        afresh, so none is stopped because of time idle before the change.

        Args:
          minutes: Minutes without client activity after which pay-as-you-go devices of the
              workspace without their own idle setting are stopped automatically: 5 to 240
              sets a custom timeout, 0 turns auto-stop off for them, null removes the
              workspace setting so the platform default applies again (if any). 1 to 4 are
              rejected.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        return await self._put(
            "/devices/idle-timeout",
            body=await async_maybe_transform({"minutes": minutes}, idle_timeout_update_params.IdleTimeoutUpdateParams),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=IdleTimeoutUpdateResponse,
        )


class IdleTimeoutResourceWithRawResponse:
    def __init__(self, idle_timeout: IdleTimeoutResource) -> None:
        self._idle_timeout = idle_timeout

        self.retrieve = to_raw_response_wrapper(
            idle_timeout.retrieve,
        )
        self.update = to_raw_response_wrapper(
            idle_timeout.update,
        )


class AsyncIdleTimeoutResourceWithRawResponse:
    def __init__(self, idle_timeout: AsyncIdleTimeoutResource) -> None:
        self._idle_timeout = idle_timeout

        self.retrieve = async_to_raw_response_wrapper(
            idle_timeout.retrieve,
        )
        self.update = async_to_raw_response_wrapper(
            idle_timeout.update,
        )


class IdleTimeoutResourceWithStreamingResponse:
    def __init__(self, idle_timeout: IdleTimeoutResource) -> None:
        self._idle_timeout = idle_timeout

        self.retrieve = to_streamed_response_wrapper(
            idle_timeout.retrieve,
        )
        self.update = to_streamed_response_wrapper(
            idle_timeout.update,
        )


class AsyncIdleTimeoutResourceWithStreamingResponse:
    def __init__(self, idle_timeout: AsyncIdleTimeoutResource) -> None:
        self._idle_timeout = idle_timeout

        self.retrieve = async_to_streamed_response_wrapper(
            idle_timeout.retrieve,
        )
        self.update = async_to_streamed_response_wrapper(
            idle_timeout.update,
        )
