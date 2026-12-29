# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal

import httpx

from ..types import commerce_catalog_params
from .._types import Body, Omit, Query, Headers, NotGiven, omit, not_given
from .._utils import maybe_transform, async_maybe_transform
from .._compat import cached_property
from .._resource import SyncAPIResource, AsyncAPIResource
from .._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from .._base_client import make_request_options
from ..types.commerce_balance_response import CommerceBalanceResponse
from ..types.commerce_catalog_response import CommerceCatalogResponse
from ..types.commerce_devices_response import CommerceDevicesResponse

__all__ = ["CommerceResource", "AsyncCommerceResource"]


class CommerceResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> CommerceResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/droidrun/mobilerun-sdk-python#accessing-raw-response-data-eg-headers
        """
        return CommerceResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> CommerceResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/droidrun/mobilerun-sdk-python#with_streaming_response
        """
        return CommerceResourceWithStreamingResponse(self)

    def balance(
        self,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CommerceBalanceResponse:
        """Get the balance, entitlements and usage of the organization"""
        return self._get(
            "/commerce/balance",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=CommerceBalanceResponse,
        )

    def catalog(
        self,
        *,
        category: Literal["plan", "device", "proxy", "number", "mailbox", "top_up"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CommerceCatalogResponse:
        """
        List the plans and add-ons that can be purchased

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get(
            "/commerce/catalog",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform({"category": category}, commerce_catalog_params.CommerceCatalogParams),
            ),
            cast_to=CommerceCatalogResponse,
        )

    def devices(
        self,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CommerceDevicesResponse:
        """List the cloud devices that can be purchased"""
        return self._get(
            "/commerce/devices",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=CommerceDevicesResponse,
        )


class AsyncCommerceResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncCommerceResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/droidrun/mobilerun-sdk-python#accessing-raw-response-data-eg-headers
        """
        return AsyncCommerceResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncCommerceResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/droidrun/mobilerun-sdk-python#with_streaming_response
        """
        return AsyncCommerceResourceWithStreamingResponse(self)

    async def balance(
        self,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CommerceBalanceResponse:
        """Get the balance, entitlements and usage of the organization"""
        return await self._get(
            "/commerce/balance",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=CommerceBalanceResponse,
        )

    async def catalog(
        self,
        *,
        category: Literal["plan", "device", "proxy", "number", "mailbox", "top_up"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CommerceCatalogResponse:
        """
        List the plans and add-ons that can be purchased

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._get(
            "/commerce/catalog",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {"category": category}, commerce_catalog_params.CommerceCatalogParams
                ),
            ),
            cast_to=CommerceCatalogResponse,
        )

    async def devices(
        self,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CommerceDevicesResponse:
        """List the cloud devices that can be purchased"""
        return await self._get(
            "/commerce/devices",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=CommerceDevicesResponse,
        )


class CommerceResourceWithRawResponse:
    def __init__(self, commerce: CommerceResource) -> None:
        self._commerce = commerce

        self.balance = to_raw_response_wrapper(
            commerce.balance,
        )
        self.catalog = to_raw_response_wrapper(
            commerce.catalog,
        )
        self.devices = to_raw_response_wrapper(
            commerce.devices,
        )


class AsyncCommerceResourceWithRawResponse:
    def __init__(self, commerce: AsyncCommerceResource) -> None:
        self._commerce = commerce

        self.balance = async_to_raw_response_wrapper(
            commerce.balance,
        )
        self.catalog = async_to_raw_response_wrapper(
            commerce.catalog,
        )
        self.devices = async_to_raw_response_wrapper(
            commerce.devices,
        )


class CommerceResourceWithStreamingResponse:
    def __init__(self, commerce: CommerceResource) -> None:
        self._commerce = commerce

        self.balance = to_streamed_response_wrapper(
            commerce.balance,
        )
        self.catalog = to_streamed_response_wrapper(
            commerce.catalog,
        )
        self.devices = to_streamed_response_wrapper(
            commerce.devices,
        )


class AsyncCommerceResourceWithStreamingResponse:
    def __init__(self, commerce: AsyncCommerceResource) -> None:
        self._commerce = commerce

        self.balance = async_to_streamed_response_wrapper(
            commerce.balance,
        )
        self.catalog = async_to_streamed_response_wrapper(
            commerce.catalog,
        )
        self.devices = async_to_streamed_response_wrapper(
            commerce.devices,
        )
