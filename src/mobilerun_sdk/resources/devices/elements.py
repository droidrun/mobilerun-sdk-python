# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import overload

import httpx

from ..._types import Body, Omit, Query, Headers, NotGiven, omit, not_given
from ..._utils import is_given, path_template, required_args, maybe_transform, strip_not_given, async_maybe_transform
from ..._compat import cached_property
from ..._resource import SyncAPIResource, AsyncAPIResource
from ..._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ..._base_client import make_request_options
from ...types.devices import element_find_params
from ...types.devices.element_find_result import ElementFindResult

__all__ = ["ElementsResource", "AsyncElementsResource"]


class ElementsResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> ElementsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/droidrun/mobilerun-sdk-python#accessing-raw-response-data-eg-headers
        """
        return ElementsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> ElementsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/droidrun/mobilerun-sdk-python#with_streaming_response
        """
        return ElementsResourceWithStreamingResponse(self)

    @overload
    def find(
        self,
        device_id: str,
        *,
        text: str,
        id: str | Omit = omit,
        any_contains: str | Omit = omit,
        description: str | Omit = omit,
        description_contains: str | Omit = omit,
        index: int | Omit = omit,
        limit: int | Omit = omit,
        on_screen: bool | Omit = omit,
        text_contains: str | Omit = omit,
        wait_ms: int | Omit = omit,
        x_device_display_id: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> ElementFindResult:
        """Find elements in the main accessibility tree using literal AND criteria.

        Returns
        pre-order matches and freshness metadata; optionally waits for at least one
        match. Does not search the keyboard tree or prove occlusion.

        Args:
          text: Literal criterion; all supplied criteria are ANDed. Contains criteria are
              case-insensitive substrings.

          id: Literal criterion; all supplied criteria are ANDed. Contains criteria are
              case-insensitive substrings.

          any_contains: Literal criterion; all supplied criteria are ANDed. Contains criteria are
              case-insensitive substrings.

          description: Literal criterion; all supplied criteria are ANDed. Contains criteria are
              case-insensitive substrings.

          description_contains: Literal criterion; all supplied criteria are ANDed. Contains criteria are
              case-insensitive substrings.

          index: Zero-based pre-order index among matches, after onScreen filtering where
              applicable.

          on_screen: Filter to valid bounds intersecting the screen and enclosing scroll containers.
              Does not prove visibility or enabled state.

          text_contains: Literal criterion; all supplied criteria are ANDed. Contains criteria are
              case-insensitive substrings.

          wait_ms: Lookup budget including state reads. 0 means one read (at most 10 seconds);
              positive values wait 250 ms between reads. The input acknowledgement is
              separate.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        ...

    @overload
    def find(
        self,
        device_id: str,
        *,
        id: str,
        any_contains: str | Omit = omit,
        description: str | Omit = omit,
        description_contains: str | Omit = omit,
        index: int | Omit = omit,
        limit: int | Omit = omit,
        on_screen: bool | Omit = omit,
        text: str | Omit = omit,
        text_contains: str | Omit = omit,
        wait_ms: int | Omit = omit,
        x_device_display_id: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> ElementFindResult:
        """Find elements in the main accessibility tree using literal AND criteria.

        Returns
        pre-order matches and freshness metadata; optionally waits for at least one
        match. Does not search the keyboard tree or prove occlusion.

        Args:
          id: Literal criterion; all supplied criteria are ANDed. Contains criteria are
              case-insensitive substrings.

          any_contains: Literal criterion; all supplied criteria are ANDed. Contains criteria are
              case-insensitive substrings.

          description: Literal criterion; all supplied criteria are ANDed. Contains criteria are
              case-insensitive substrings.

          description_contains: Literal criterion; all supplied criteria are ANDed. Contains criteria are
              case-insensitive substrings.

          index: Zero-based pre-order index among matches, after onScreen filtering where
              applicable.

          on_screen: Filter to valid bounds intersecting the screen and enclosing scroll containers.
              Does not prove visibility or enabled state.

          text: Literal criterion; all supplied criteria are ANDed. Contains criteria are
              case-insensitive substrings.

          text_contains: Literal criterion; all supplied criteria are ANDed. Contains criteria are
              case-insensitive substrings.

          wait_ms: Lookup budget including state reads. 0 means one read (at most 10 seconds);
              positive values wait 250 ms between reads. The input acknowledgement is
              separate.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        ...

    @overload
    def find(
        self,
        device_id: str,
        *,
        description: str,
        id: str | Omit = omit,
        any_contains: str | Omit = omit,
        description_contains: str | Omit = omit,
        index: int | Omit = omit,
        limit: int | Omit = omit,
        on_screen: bool | Omit = omit,
        text: str | Omit = omit,
        text_contains: str | Omit = omit,
        wait_ms: int | Omit = omit,
        x_device_display_id: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> ElementFindResult:
        """Find elements in the main accessibility tree using literal AND criteria.

        Returns
        pre-order matches and freshness metadata; optionally waits for at least one
        match. Does not search the keyboard tree or prove occlusion.

        Args:
          description: Literal criterion; all supplied criteria are ANDed. Contains criteria are
              case-insensitive substrings.

          id: Literal criterion; all supplied criteria are ANDed. Contains criteria are
              case-insensitive substrings.

          any_contains: Literal criterion; all supplied criteria are ANDed. Contains criteria are
              case-insensitive substrings.

          description_contains: Literal criterion; all supplied criteria are ANDed. Contains criteria are
              case-insensitive substrings.

          index: Zero-based pre-order index among matches, after onScreen filtering where
              applicable.

          on_screen: Filter to valid bounds intersecting the screen and enclosing scroll containers.
              Does not prove visibility or enabled state.

          text: Literal criterion; all supplied criteria are ANDed. Contains criteria are
              case-insensitive substrings.

          text_contains: Literal criterion; all supplied criteria are ANDed. Contains criteria are
              case-insensitive substrings.

          wait_ms: Lookup budget including state reads. 0 means one read (at most 10 seconds);
              positive values wait 250 ms between reads. The input acknowledgement is
              separate.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        ...

    @overload
    def find(
        self,
        device_id: str,
        *,
        text_contains: str,
        id: str | Omit = omit,
        any_contains: str | Omit = omit,
        description: str | Omit = omit,
        description_contains: str | Omit = omit,
        index: int | Omit = omit,
        limit: int | Omit = omit,
        on_screen: bool | Omit = omit,
        text: str | Omit = omit,
        wait_ms: int | Omit = omit,
        x_device_display_id: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> ElementFindResult:
        """Find elements in the main accessibility tree using literal AND criteria.

        Returns
        pre-order matches and freshness metadata; optionally waits for at least one
        match. Does not search the keyboard tree or prove occlusion.

        Args:
          text_contains: Literal criterion; all supplied criteria are ANDed. Contains criteria are
              case-insensitive substrings.

          id: Literal criterion; all supplied criteria are ANDed. Contains criteria are
              case-insensitive substrings.

          any_contains: Literal criterion; all supplied criteria are ANDed. Contains criteria are
              case-insensitive substrings.

          description: Literal criterion; all supplied criteria are ANDed. Contains criteria are
              case-insensitive substrings.

          description_contains: Literal criterion; all supplied criteria are ANDed. Contains criteria are
              case-insensitive substrings.

          index: Zero-based pre-order index among matches, after onScreen filtering where
              applicable.

          on_screen: Filter to valid bounds intersecting the screen and enclosing scroll containers.
              Does not prove visibility or enabled state.

          text: Literal criterion; all supplied criteria are ANDed. Contains criteria are
              case-insensitive substrings.

          wait_ms: Lookup budget including state reads. 0 means one read (at most 10 seconds);
              positive values wait 250 ms between reads. The input acknowledgement is
              separate.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        ...

    @overload
    def find(
        self,
        device_id: str,
        *,
        description_contains: str,
        id: str | Omit = omit,
        any_contains: str | Omit = omit,
        description: str | Omit = omit,
        index: int | Omit = omit,
        limit: int | Omit = omit,
        on_screen: bool | Omit = omit,
        text: str | Omit = omit,
        text_contains: str | Omit = omit,
        wait_ms: int | Omit = omit,
        x_device_display_id: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> ElementFindResult:
        """Find elements in the main accessibility tree using literal AND criteria.

        Returns
        pre-order matches and freshness metadata; optionally waits for at least one
        match. Does not search the keyboard tree or prove occlusion.

        Args:
          description_contains: Literal criterion; all supplied criteria are ANDed. Contains criteria are
              case-insensitive substrings.

          id: Literal criterion; all supplied criteria are ANDed. Contains criteria are
              case-insensitive substrings.

          any_contains: Literal criterion; all supplied criteria are ANDed. Contains criteria are
              case-insensitive substrings.

          description: Literal criterion; all supplied criteria are ANDed. Contains criteria are
              case-insensitive substrings.

          index: Zero-based pre-order index among matches, after onScreen filtering where
              applicable.

          on_screen: Filter to valid bounds intersecting the screen and enclosing scroll containers.
              Does not prove visibility or enabled state.

          text: Literal criterion; all supplied criteria are ANDed. Contains criteria are
              case-insensitive substrings.

          text_contains: Literal criterion; all supplied criteria are ANDed. Contains criteria are
              case-insensitive substrings.

          wait_ms: Lookup budget including state reads. 0 means one read (at most 10 seconds);
              positive values wait 250 ms between reads. The input acknowledgement is
              separate.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        ...

    @overload
    def find(
        self,
        device_id: str,
        *,
        any_contains: str,
        id: str | Omit = omit,
        description: str | Omit = omit,
        description_contains: str | Omit = omit,
        index: int | Omit = omit,
        limit: int | Omit = omit,
        on_screen: bool | Omit = omit,
        text: str | Omit = omit,
        text_contains: str | Omit = omit,
        wait_ms: int | Omit = omit,
        x_device_display_id: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> ElementFindResult:
        """Find elements in the main accessibility tree using literal AND criteria.

        Returns
        pre-order matches and freshness metadata; optionally waits for at least one
        match. Does not search the keyboard tree or prove occlusion.

        Args:
          any_contains: Literal criterion; all supplied criteria are ANDed. Contains criteria are
              case-insensitive substrings.

          id: Literal criterion; all supplied criteria are ANDed. Contains criteria are
              case-insensitive substrings.

          description: Literal criterion; all supplied criteria are ANDed. Contains criteria are
              case-insensitive substrings.

          description_contains: Literal criterion; all supplied criteria are ANDed. Contains criteria are
              case-insensitive substrings.

          index: Zero-based pre-order index among matches, after onScreen filtering where
              applicable.

          on_screen: Filter to valid bounds intersecting the screen and enclosing scroll containers.
              Does not prove visibility or enabled state.

          text: Literal criterion; all supplied criteria are ANDed. Contains criteria are
              case-insensitive substrings.

          text_contains: Literal criterion; all supplied criteria are ANDed. Contains criteria are
              case-insensitive substrings.

          wait_ms: Lookup budget including state reads. 0 means one read (at most 10 seconds);
              positive values wait 250 ms between reads. The input acknowledgement is
              separate.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        ...

    @required_args(["text"], ["id"], ["description"], ["text_contains"], ["description_contains"], ["any_contains"])
    def find(
        self,
        device_id: str,
        *,
        text: str | Omit = omit,
        id: str | Omit = omit,
        any_contains: str | Omit = omit,
        description: str | Omit = omit,
        description_contains: str | Omit = omit,
        index: int | Omit = omit,
        limit: int | Omit = omit,
        on_screen: bool | Omit = omit,
        text_contains: str | Omit = omit,
        wait_ms: int | Omit = omit,
        x_device_display_id: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> ElementFindResult:
        if not device_id:
            raise ValueError(f"Expected a non-empty value for `device_id` but received {device_id!r}")
        extra_headers = {
            **strip_not_given(
                {"X-Device-Display-ID": str(x_device_display_id) if is_given(x_device_display_id) else not_given}
            ),
            **(extra_headers or {}),
        }
        return self._post(
            path_template("/devices/{device_id}/elements/find", device_id=device_id),
            body=maybe_transform(
                {
                    "text": text,
                    "id": id,
                    "any_contains": any_contains,
                    "description": description,
                    "description_contains": description_contains,
                    "index": index,
                    "limit": limit,
                    "on_screen": on_screen,
                    "text_contains": text_contains,
                    "wait_ms": wait_ms,
                },
                element_find_params.ElementFindParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=ElementFindResult,
        )


class AsyncElementsResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncElementsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/droidrun/mobilerun-sdk-python#accessing-raw-response-data-eg-headers
        """
        return AsyncElementsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncElementsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/droidrun/mobilerun-sdk-python#with_streaming_response
        """
        return AsyncElementsResourceWithStreamingResponse(self)

    @overload
    async def find(
        self,
        device_id: str,
        *,
        text: str,
        id: str | Omit = omit,
        any_contains: str | Omit = omit,
        description: str | Omit = omit,
        description_contains: str | Omit = omit,
        index: int | Omit = omit,
        limit: int | Omit = omit,
        on_screen: bool | Omit = omit,
        text_contains: str | Omit = omit,
        wait_ms: int | Omit = omit,
        x_device_display_id: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> ElementFindResult:
        """Find elements in the main accessibility tree using literal AND criteria.

        Returns
        pre-order matches and freshness metadata; optionally waits for at least one
        match. Does not search the keyboard tree or prove occlusion.

        Args:
          text: Literal criterion; all supplied criteria are ANDed. Contains criteria are
              case-insensitive substrings.

          id: Literal criterion; all supplied criteria are ANDed. Contains criteria are
              case-insensitive substrings.

          any_contains: Literal criterion; all supplied criteria are ANDed. Contains criteria are
              case-insensitive substrings.

          description: Literal criterion; all supplied criteria are ANDed. Contains criteria are
              case-insensitive substrings.

          description_contains: Literal criterion; all supplied criteria are ANDed. Contains criteria are
              case-insensitive substrings.

          index: Zero-based pre-order index among matches, after onScreen filtering where
              applicable.

          on_screen: Filter to valid bounds intersecting the screen and enclosing scroll containers.
              Does not prove visibility or enabled state.

          text_contains: Literal criterion; all supplied criteria are ANDed. Contains criteria are
              case-insensitive substrings.

          wait_ms: Lookup budget including state reads. 0 means one read (at most 10 seconds);
              positive values wait 250 ms between reads. The input acknowledgement is
              separate.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        ...

    @overload
    async def find(
        self,
        device_id: str,
        *,
        id: str,
        any_contains: str | Omit = omit,
        description: str | Omit = omit,
        description_contains: str | Omit = omit,
        index: int | Omit = omit,
        limit: int | Omit = omit,
        on_screen: bool | Omit = omit,
        text: str | Omit = omit,
        text_contains: str | Omit = omit,
        wait_ms: int | Omit = omit,
        x_device_display_id: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> ElementFindResult:
        """Find elements in the main accessibility tree using literal AND criteria.

        Returns
        pre-order matches and freshness metadata; optionally waits for at least one
        match. Does not search the keyboard tree or prove occlusion.

        Args:
          id: Literal criterion; all supplied criteria are ANDed. Contains criteria are
              case-insensitive substrings.

          any_contains: Literal criterion; all supplied criteria are ANDed. Contains criteria are
              case-insensitive substrings.

          description: Literal criterion; all supplied criteria are ANDed. Contains criteria are
              case-insensitive substrings.

          description_contains: Literal criterion; all supplied criteria are ANDed. Contains criteria are
              case-insensitive substrings.

          index: Zero-based pre-order index among matches, after onScreen filtering where
              applicable.

          on_screen: Filter to valid bounds intersecting the screen and enclosing scroll containers.
              Does not prove visibility or enabled state.

          text: Literal criterion; all supplied criteria are ANDed. Contains criteria are
              case-insensitive substrings.

          text_contains: Literal criterion; all supplied criteria are ANDed. Contains criteria are
              case-insensitive substrings.

          wait_ms: Lookup budget including state reads. 0 means one read (at most 10 seconds);
              positive values wait 250 ms between reads. The input acknowledgement is
              separate.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        ...

    @overload
    async def find(
        self,
        device_id: str,
        *,
        description: str,
        id: str | Omit = omit,
        any_contains: str | Omit = omit,
        description_contains: str | Omit = omit,
        index: int | Omit = omit,
        limit: int | Omit = omit,
        on_screen: bool | Omit = omit,
        text: str | Omit = omit,
        text_contains: str | Omit = omit,
        wait_ms: int | Omit = omit,
        x_device_display_id: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> ElementFindResult:
        """Find elements in the main accessibility tree using literal AND criteria.

        Returns
        pre-order matches and freshness metadata; optionally waits for at least one
        match. Does not search the keyboard tree or prove occlusion.

        Args:
          description: Literal criterion; all supplied criteria are ANDed. Contains criteria are
              case-insensitive substrings.

          id: Literal criterion; all supplied criteria are ANDed. Contains criteria are
              case-insensitive substrings.

          any_contains: Literal criterion; all supplied criteria are ANDed. Contains criteria are
              case-insensitive substrings.

          description_contains: Literal criterion; all supplied criteria are ANDed. Contains criteria are
              case-insensitive substrings.

          index: Zero-based pre-order index among matches, after onScreen filtering where
              applicable.

          on_screen: Filter to valid bounds intersecting the screen and enclosing scroll containers.
              Does not prove visibility or enabled state.

          text: Literal criterion; all supplied criteria are ANDed. Contains criteria are
              case-insensitive substrings.

          text_contains: Literal criterion; all supplied criteria are ANDed. Contains criteria are
              case-insensitive substrings.

          wait_ms: Lookup budget including state reads. 0 means one read (at most 10 seconds);
              positive values wait 250 ms between reads. The input acknowledgement is
              separate.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        ...

    @overload
    async def find(
        self,
        device_id: str,
        *,
        text_contains: str,
        id: str | Omit = omit,
        any_contains: str | Omit = omit,
        description: str | Omit = omit,
        description_contains: str | Omit = omit,
        index: int | Omit = omit,
        limit: int | Omit = omit,
        on_screen: bool | Omit = omit,
        text: str | Omit = omit,
        wait_ms: int | Omit = omit,
        x_device_display_id: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> ElementFindResult:
        """Find elements in the main accessibility tree using literal AND criteria.

        Returns
        pre-order matches and freshness metadata; optionally waits for at least one
        match. Does not search the keyboard tree or prove occlusion.

        Args:
          text_contains: Literal criterion; all supplied criteria are ANDed. Contains criteria are
              case-insensitive substrings.

          id: Literal criterion; all supplied criteria are ANDed. Contains criteria are
              case-insensitive substrings.

          any_contains: Literal criterion; all supplied criteria are ANDed. Contains criteria are
              case-insensitive substrings.

          description: Literal criterion; all supplied criteria are ANDed. Contains criteria are
              case-insensitive substrings.

          description_contains: Literal criterion; all supplied criteria are ANDed. Contains criteria are
              case-insensitive substrings.

          index: Zero-based pre-order index among matches, after onScreen filtering where
              applicable.

          on_screen: Filter to valid bounds intersecting the screen and enclosing scroll containers.
              Does not prove visibility or enabled state.

          text: Literal criterion; all supplied criteria are ANDed. Contains criteria are
              case-insensitive substrings.

          wait_ms: Lookup budget including state reads. 0 means one read (at most 10 seconds);
              positive values wait 250 ms between reads. The input acknowledgement is
              separate.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        ...

    @overload
    async def find(
        self,
        device_id: str,
        *,
        description_contains: str,
        id: str | Omit = omit,
        any_contains: str | Omit = omit,
        description: str | Omit = omit,
        index: int | Omit = omit,
        limit: int | Omit = omit,
        on_screen: bool | Omit = omit,
        text: str | Omit = omit,
        text_contains: str | Omit = omit,
        wait_ms: int | Omit = omit,
        x_device_display_id: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> ElementFindResult:
        """Find elements in the main accessibility tree using literal AND criteria.

        Returns
        pre-order matches and freshness metadata; optionally waits for at least one
        match. Does not search the keyboard tree or prove occlusion.

        Args:
          description_contains: Literal criterion; all supplied criteria are ANDed. Contains criteria are
              case-insensitive substrings.

          id: Literal criterion; all supplied criteria are ANDed. Contains criteria are
              case-insensitive substrings.

          any_contains: Literal criterion; all supplied criteria are ANDed. Contains criteria are
              case-insensitive substrings.

          description: Literal criterion; all supplied criteria are ANDed. Contains criteria are
              case-insensitive substrings.

          index: Zero-based pre-order index among matches, after onScreen filtering where
              applicable.

          on_screen: Filter to valid bounds intersecting the screen and enclosing scroll containers.
              Does not prove visibility or enabled state.

          text: Literal criterion; all supplied criteria are ANDed. Contains criteria are
              case-insensitive substrings.

          text_contains: Literal criterion; all supplied criteria are ANDed. Contains criteria are
              case-insensitive substrings.

          wait_ms: Lookup budget including state reads. 0 means one read (at most 10 seconds);
              positive values wait 250 ms between reads. The input acknowledgement is
              separate.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        ...

    @overload
    async def find(
        self,
        device_id: str,
        *,
        any_contains: str,
        id: str | Omit = omit,
        description: str | Omit = omit,
        description_contains: str | Omit = omit,
        index: int | Omit = omit,
        limit: int | Omit = omit,
        on_screen: bool | Omit = omit,
        text: str | Omit = omit,
        text_contains: str | Omit = omit,
        wait_ms: int | Omit = omit,
        x_device_display_id: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> ElementFindResult:
        """Find elements in the main accessibility tree using literal AND criteria.

        Returns
        pre-order matches and freshness metadata; optionally waits for at least one
        match. Does not search the keyboard tree or prove occlusion.

        Args:
          any_contains: Literal criterion; all supplied criteria are ANDed. Contains criteria are
              case-insensitive substrings.

          id: Literal criterion; all supplied criteria are ANDed. Contains criteria are
              case-insensitive substrings.

          description: Literal criterion; all supplied criteria are ANDed. Contains criteria are
              case-insensitive substrings.

          description_contains: Literal criterion; all supplied criteria are ANDed. Contains criteria are
              case-insensitive substrings.

          index: Zero-based pre-order index among matches, after onScreen filtering where
              applicable.

          on_screen: Filter to valid bounds intersecting the screen and enclosing scroll containers.
              Does not prove visibility or enabled state.

          text: Literal criterion; all supplied criteria are ANDed. Contains criteria are
              case-insensitive substrings.

          text_contains: Literal criterion; all supplied criteria are ANDed. Contains criteria are
              case-insensitive substrings.

          wait_ms: Lookup budget including state reads. 0 means one read (at most 10 seconds);
              positive values wait 250 ms between reads. The input acknowledgement is
              separate.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        ...

    @required_args(["text"], ["id"], ["description"], ["text_contains"], ["description_contains"], ["any_contains"])
    async def find(
        self,
        device_id: str,
        *,
        text: str | Omit = omit,
        id: str | Omit = omit,
        any_contains: str | Omit = omit,
        description: str | Omit = omit,
        description_contains: str | Omit = omit,
        index: int | Omit = omit,
        limit: int | Omit = omit,
        on_screen: bool | Omit = omit,
        text_contains: str | Omit = omit,
        wait_ms: int | Omit = omit,
        x_device_display_id: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> ElementFindResult:
        if not device_id:
            raise ValueError(f"Expected a non-empty value for `device_id` but received {device_id!r}")
        extra_headers = {
            **strip_not_given(
                {"X-Device-Display-ID": str(x_device_display_id) if is_given(x_device_display_id) else not_given}
            ),
            **(extra_headers or {}),
        }
        return await self._post(
            path_template("/devices/{device_id}/elements/find", device_id=device_id),
            body=await async_maybe_transform(
                {
                    "text": text,
                    "id": id,
                    "any_contains": any_contains,
                    "description": description,
                    "description_contains": description_contains,
                    "index": index,
                    "limit": limit,
                    "on_screen": on_screen,
                    "text_contains": text_contains,
                    "wait_ms": wait_ms,
                },
                element_find_params.ElementFindParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=ElementFindResult,
        )


class ElementsResourceWithRawResponse:
    def __init__(self, elements: ElementsResource) -> None:
        self._elements = elements

        self.find = to_raw_response_wrapper(
            elements.find,
        )


class AsyncElementsResourceWithRawResponse:
    def __init__(self, elements: AsyncElementsResource) -> None:
        self._elements = elements

        self.find = async_to_raw_response_wrapper(
            elements.find,
        )


class ElementsResourceWithStreamingResponse:
    def __init__(self, elements: ElementsResource) -> None:
        self._elements = elements

        self.find = to_streamed_response_wrapper(
            elements.find,
        )


class AsyncElementsResourceWithStreamingResponse:
    def __init__(self, elements: AsyncElementsResource) -> None:
        self._elements = elements

        self.find = async_to_streamed_response_wrapper(
            elements.find,
        )
