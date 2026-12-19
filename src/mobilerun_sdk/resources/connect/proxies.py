# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List, Union, Optional
from datetime import datetime
from typing_extensions import Literal

import httpx

from ..._types import Body, Omit, Query, Headers, NoneType, NotGiven, omit, not_given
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
from ...types.connect import proxy_buy_params, proxy_list_params, proxy_update_params, proxy_list_connections_params
from ...types.connect.proxy_buy_response import ProxyBuyResponse
from ...types.connect.proxy_list_response import ProxyListResponse
from ...types.connect.proxy_ping_response import ProxyPingResponse
from ...types.connect.proxy_quota_response import ProxyQuotaResponse
from ...types.connect.proxy_rotate_response import ProxyRotateResponse
from ...types.connect.proxy_update_response import ProxyUpdateResponse
from ...types.connect.proxy_checkout_response import ProxyCheckoutResponse
from ...types.connect.proxy_retrieve_response import ProxyRetrieveResponse
from ...types.connect.proxy_ensure_healthy_response import ProxyEnsureHealthyResponse
from ...types.connect.proxy_list_connections_response import ProxyListConnectionsResponse

__all__ = ["ProxiesResource", "AsyncProxiesResource"]


class ProxiesResource(SyncAPIResource):
    """Manage your Mobilerun Connect Proxies"""

    @cached_property
    def with_raw_response(self) -> ProxiesResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/droidrun/mobilerun-sdk-python#accessing-raw-response-data-eg-headers
        """
        return ProxiesResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> ProxiesResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/droidrun/mobilerun-sdk-python#with_streaming_response
        """
        return ProxiesResourceWithStreamingResponse(self)

    def retrieve(
        self,
        id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ProxyRetrieveResponse:
        """Returns the proxy identified by the path ID.

        The response includes the proxy's
        password.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return self._get(
            path_template("/connect/proxies/{id}", id=id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ProxyRetrieveResponse,
        )

    def update(
        self,
        id: str,
        *,
        name: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> ProxyUpdateResponse:
        """
        Renames the proxy identified by the path ID.

        Args:
          name: New display name, up to 64 characters excluding surrounding whitespace, and
              containing no NUL. Send null (or an empty/whitespace-only string) to drop a
              custom name and go back to the generated label. Omit to leave the name
              unchanged.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return self._patch(
            path_template("/connect/proxies/{id}", id=id),
            body=maybe_transform({"name": name}, proxy_update_params.ProxyUpdateParams),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=ProxyUpdateResponse,
        )

    def list(
        self,
        *,
        country: str | Omit = omit,
        page: int | Omit = omit,
        page_size: int | Omit = omit,
        type: List[Literal["dedicated_residential", "residential", "mobile"]] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ProxyListResponse:
        """Returns proxies owned by the caller.

        Credentials are omitted from the list.

        Args:
          country: Filter to proxies in this country (ISO 3166-1 alpha-2, lowercase).

          page: Page number (1-based).

          page_size: Number of items per page.

          type: Filter to proxies of these types. Repeat the parameter for several types
              (`?type=a&type=b`).

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get(
            "/connect/proxies",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "country": country,
                        "page": page,
                        "page_size": page_size,
                        "type": type,
                    },
                    proxy_list_params.ProxyListParams,
                ),
            ),
            cast_to=ProxyListResponse,
        )

    def buy(
        self,
        *,
        country: str,
        type: Literal["dedicated_residential", "residential", "mobile"],
        feature: str | Omit = omit,
        name: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> ProxyBuyResponse:
        """
        Provisions a proxy of the requested type for the caller in the selected country.

        Args:
          country: ISO 3166-1 alpha-2 country code to provision the proxy in.

          feature: The traffic feature (tier) to serve and bill this proxy with. Omit to use the
              best tier the account has balance on.

          name: Display name for the proxy, up to 64 characters excluding surrounding
              whitespace, and containing no NUL. Omit it (or send only whitespace) to get a
              generated label built from the country, type, and id.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        return self._post(
            "/connect/proxies",
            body=maybe_transform(
                {
                    "country": country,
                    "type": type,
                    "feature": feature,
                    "name": name,
                },
                proxy_buy_params.ProxyBuyParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=ProxyBuyResponse,
        )

    def cancel(
        self,
        id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> None:
        """
        Deletes the proxy identified by the path ID and releases its provisioning.
        Returns 404 if no such proxy exists for the caller.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._delete(
            path_template("/connect/proxies/{id}", id=id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=NoneType,
        )

    def checkout(
        self,
        id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> ProxyCheckoutResponse:
        """
        Refreshes a pending dedicated proxy's checkout on explicit payment intent.
        Already-paid proxies (provisioning, active, or cancelling) return their current
        status without a payment URL. An expired checkout requires a new purchase.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return self._post(
            path_template("/connect/proxies/{id}/checkout", id=id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=ProxyCheckoutResponse,
        )

    def ensure_healthy(
        self,
        id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> ProxyEnsureHealthyResponse:
        """
        Checks right now that the proxy's upstream accepts a connection through its
        current session. If the upstream refuses the session and the proxy is a rotating
        (sticky-session) proxy, the proxy is moved onto a fresh session that has been
        checked to work; its credentials and country stay the same, its exit IP changes.
        Intended for callers that are about to depend on the proxy (e.g. while
        provisioning a phone). After `rotated`, the gateway uses the new session within
        about 30 seconds. For a proxy in a rotating (shared) pool, the check probes the
        exit the proxy shares with others: a refusal that a second probe confirms moves
        the proxy, and every proxy sharing that exit, to another exit and answers
        `rotated`; the next connection uses the new exit, and connections still open on
        the old one are closed. A dedicated proxy is only checked, never moved. A
        `refused` or `unreachable` result is not an error: the response describes the
        proxy's state.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return self._post(
            path_template("/connect/proxies/{id}/ensure-healthy", id=id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=ProxyEnsureHealthyResponse,
        )

    def list_connections(
        self,
        id: str,
        *,
        close_reason: str | Omit = omit,
        country: str | Omit = omit,
        dst_host: str | Omit = omit,
        dst_port: int | Omit = omit,
        ended_after: Union[str, datetime] | Omit = omit,
        ended_before: Union[str, datetime] | Omit = omit,
        max_bytes_in: int | Omit = omit,
        max_bytes_out: int | Omit = omit,
        max_duration_ms: int | Omit = omit,
        max_total_bytes: int | Omit = omit,
        min_bytes_in: int | Omit = omit,
        min_bytes_out: int | Omit = omit,
        min_duration_ms: int | Omit = omit,
        min_total_bytes: int | Omit = omit,
        order: Literal["asc", "desc"] | Omit = omit,
        order_by: Literal["startedAt", "endedAt", "bytesIn", "bytesOut", "totalBytes", "durationMs"] | Omit = omit,
        page: int | Omit = omit,
        page_size: int | Omit = omit,
        protocol: Literal["tcp", "udp", "unknown"] | Omit = omit,
        provider: str | Omit = omit,
        session_id: str | Omit = omit,
        started_after: Union[str, datetime] | Omit = omit,
        started_before: Union[str, datetime] | Omit = omit,
        status: Literal["active", "closed"] | Omit = omit,
        user_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ProxyListConnectionsResponse:
        """
        Returns the connection history recorded for this proxy, one item per connection
        (aggregated across the connection's lifetime). Supports filtering on every
        property plus ordering and pagination. Returns 503 when connection history is
        temporarily unavailable.

        Args:
          close_reason: Filter to connections that closed with this reason (closed connections only).

          country: Filter to connections served from this upstream country (ISO 3166-1 alpha-2).

          dst_host: Filter to connections to this destination host (exact match).

          dst_port: Filter to connections to this destination port.

          ended_after: Filter to connections whose last activity was at or after this time (inclusive).

          ended_before: Filter to connections whose last activity was at or before this time
              (inclusive).

          max_bytes_in: Filter to connections with at most this many bytes received from upstream.

          max_bytes_out: Filter to connections with at most this many bytes sent to upstream.

          max_duration_ms: Filter to connections lasting at most this many milliseconds.

          max_total_bytes: Filter to connections with at most this much total traffic (bytesIn + bytesOut).

          min_bytes_in: Filter to connections with at least this many bytes received from upstream.

          min_bytes_out: Filter to connections with at least this many bytes sent to upstream.

          min_duration_ms: Filter to connections lasting at least this many milliseconds.

          min_total_bytes: Filter to connections with at least this much total traffic (bytesIn +
              bytesOut).

          order: Sort direction.

          order_by: Property to order the results by.

          page: Page number (1-based).

          page_size: Number of items per page.

          protocol: Filter to connections of this transport protocol.

          provider: Filter to connections served by this upstream provider identifier.

          session_id: Filter to a single connection by its session id.

          started_after: Filter to connections that started at or after this time (inclusive).

          started_before: Filter to connections that started at or before this time (inclusive).

          status: Filter by connection status.

          user_id: Filter to connections made by this user.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return self._get(
            path_template("/connect/proxies/{id}/connections", id=id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "close_reason": close_reason,
                        "country": country,
                        "dst_host": dst_host,
                        "dst_port": dst_port,
                        "ended_after": ended_after,
                        "ended_before": ended_before,
                        "max_bytes_in": max_bytes_in,
                        "max_bytes_out": max_bytes_out,
                        "max_duration_ms": max_duration_ms,
                        "max_total_bytes": max_total_bytes,
                        "min_bytes_in": min_bytes_in,
                        "min_bytes_out": min_bytes_out,
                        "min_duration_ms": min_duration_ms,
                        "min_total_bytes": min_total_bytes,
                        "order": order,
                        "order_by": order_by,
                        "page": page,
                        "page_size": page_size,
                        "protocol": protocol,
                        "provider": provider,
                        "session_id": session_id,
                        "started_after": started_after,
                        "started_before": started_before,
                        "status": status,
                        "user_id": user_id,
                    },
                    proxy_list_connections_params.ProxyListConnectionsParams,
                ),
            ),
            cast_to=ProxyListConnectionsResponse,
        )

    def ping(
        self,
        id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ProxyPingResponse:
        """
        Returns the most recent cached network-latency measurement for the proxy,
        sampled periodically by connecting through the proxy to a fixed target.
        `latency` is null when no measurement is available yet (e.g. the proxy is not
        active, or it has not been sampled since coming online).

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return self._get(
            path_template("/connect/proxies/{id}/ping", id=id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ProxyPingResponse,
        )

    def quota(
        self,
        id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ProxyQuotaResponse:
        """
        Answers whether new connections through the proxy are allowed right now, by the
        same check the gateway applies to a SOCKS5 connection. A proxy that is not
        billed by prepaid traffic is always usable. The balance of a prepaid proxy is
        `TRAFFIC_EXHAUSTED` once it is known and used up (`usable: false`). When the
        balance cannot be read, the quota endpoint returns `usable: true` with
        `BALANCE_UNAVAILABLE`. The gateway may still refuse the connection.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return self._get(
            path_template("/connect/proxies/{id}/quota", id=id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ProxyQuotaResponse,
        )

    def rotate(
        self,
        id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> ProxyRotateResponse:
        """Moves the proxy to another exit of its pool, so its exit IP changes.

        It never
        lands on an exit the proxy used within the pool's rotation window. Credentials,
        country and type stay the same. Only proxies on a pool with a rotation limit can
        rotate (409 otherwise); rotations are counted per owner per pool over a rolling
        window, and past the limit the call answers 429 with Retry-After. `moved`: the
        proxy uses the new exit now. `acquiring`: the new exit is being set up and the
        proxy switches to it once it is ready, meanwhile it keeps its current exit.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return self._post(
            path_template("/connect/proxies/{id}/rotate", id=id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=ProxyRotateResponse,
        )


class AsyncProxiesResource(AsyncAPIResource):
    """Manage your Mobilerun Connect Proxies"""

    @cached_property
    def with_raw_response(self) -> AsyncProxiesResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/droidrun/mobilerun-sdk-python#accessing-raw-response-data-eg-headers
        """
        return AsyncProxiesResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncProxiesResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/droidrun/mobilerun-sdk-python#with_streaming_response
        """
        return AsyncProxiesResourceWithStreamingResponse(self)

    async def retrieve(
        self,
        id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ProxyRetrieveResponse:
        """Returns the proxy identified by the path ID.

        The response includes the proxy's
        password.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return await self._get(
            path_template("/connect/proxies/{id}", id=id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ProxyRetrieveResponse,
        )

    async def update(
        self,
        id: str,
        *,
        name: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> ProxyUpdateResponse:
        """
        Renames the proxy identified by the path ID.

        Args:
          name: New display name, up to 64 characters excluding surrounding whitespace, and
              containing no NUL. Send null (or an empty/whitespace-only string) to drop a
              custom name and go back to the generated label. Omit to leave the name
              unchanged.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return await self._patch(
            path_template("/connect/proxies/{id}", id=id),
            body=await async_maybe_transform({"name": name}, proxy_update_params.ProxyUpdateParams),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=ProxyUpdateResponse,
        )

    async def list(
        self,
        *,
        country: str | Omit = omit,
        page: int | Omit = omit,
        page_size: int | Omit = omit,
        type: List[Literal["dedicated_residential", "residential", "mobile"]] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ProxyListResponse:
        """Returns proxies owned by the caller.

        Credentials are omitted from the list.

        Args:
          country: Filter to proxies in this country (ISO 3166-1 alpha-2, lowercase).

          page: Page number (1-based).

          page_size: Number of items per page.

          type: Filter to proxies of these types. Repeat the parameter for several types
              (`?type=a&type=b`).

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._get(
            "/connect/proxies",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "country": country,
                        "page": page,
                        "page_size": page_size,
                        "type": type,
                    },
                    proxy_list_params.ProxyListParams,
                ),
            ),
            cast_to=ProxyListResponse,
        )

    async def buy(
        self,
        *,
        country: str,
        type: Literal["dedicated_residential", "residential", "mobile"],
        feature: str | Omit = omit,
        name: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> ProxyBuyResponse:
        """
        Provisions a proxy of the requested type for the caller in the selected country.

        Args:
          country: ISO 3166-1 alpha-2 country code to provision the proxy in.

          feature: The traffic feature (tier) to serve and bill this proxy with. Omit to use the
              best tier the account has balance on.

          name: Display name for the proxy, up to 64 characters excluding surrounding
              whitespace, and containing no NUL. Omit it (or send only whitespace) to get a
              generated label built from the country, type, and id.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        return await self._post(
            "/connect/proxies",
            body=await async_maybe_transform(
                {
                    "country": country,
                    "type": type,
                    "feature": feature,
                    "name": name,
                },
                proxy_buy_params.ProxyBuyParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=ProxyBuyResponse,
        )

    async def cancel(
        self,
        id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> None:
        """
        Deletes the proxy identified by the path ID and releases its provisioning.
        Returns 404 if no such proxy exists for the caller.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._delete(
            path_template("/connect/proxies/{id}", id=id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=NoneType,
        )

    async def checkout(
        self,
        id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> ProxyCheckoutResponse:
        """
        Refreshes a pending dedicated proxy's checkout on explicit payment intent.
        Already-paid proxies (provisioning, active, or cancelling) return their current
        status without a payment URL. An expired checkout requires a new purchase.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return await self._post(
            path_template("/connect/proxies/{id}/checkout", id=id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=ProxyCheckoutResponse,
        )

    async def ensure_healthy(
        self,
        id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> ProxyEnsureHealthyResponse:
        """
        Checks right now that the proxy's upstream accepts a connection through its
        current session. If the upstream refuses the session and the proxy is a rotating
        (sticky-session) proxy, the proxy is moved onto a fresh session that has been
        checked to work; its credentials and country stay the same, its exit IP changes.
        Intended for callers that are about to depend on the proxy (e.g. while
        provisioning a phone). After `rotated`, the gateway uses the new session within
        about 30 seconds. For a proxy in a rotating (shared) pool, the check probes the
        exit the proxy shares with others: a refusal that a second probe confirms moves
        the proxy, and every proxy sharing that exit, to another exit and answers
        `rotated`; the next connection uses the new exit, and connections still open on
        the old one are closed. A dedicated proxy is only checked, never moved. A
        `refused` or `unreachable` result is not an error: the response describes the
        proxy's state.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return await self._post(
            path_template("/connect/proxies/{id}/ensure-healthy", id=id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=ProxyEnsureHealthyResponse,
        )

    async def list_connections(
        self,
        id: str,
        *,
        close_reason: str | Omit = omit,
        country: str | Omit = omit,
        dst_host: str | Omit = omit,
        dst_port: int | Omit = omit,
        ended_after: Union[str, datetime] | Omit = omit,
        ended_before: Union[str, datetime] | Omit = omit,
        max_bytes_in: int | Omit = omit,
        max_bytes_out: int | Omit = omit,
        max_duration_ms: int | Omit = omit,
        max_total_bytes: int | Omit = omit,
        min_bytes_in: int | Omit = omit,
        min_bytes_out: int | Omit = omit,
        min_duration_ms: int | Omit = omit,
        min_total_bytes: int | Omit = omit,
        order: Literal["asc", "desc"] | Omit = omit,
        order_by: Literal["startedAt", "endedAt", "bytesIn", "bytesOut", "totalBytes", "durationMs"] | Omit = omit,
        page: int | Omit = omit,
        page_size: int | Omit = omit,
        protocol: Literal["tcp", "udp", "unknown"] | Omit = omit,
        provider: str | Omit = omit,
        session_id: str | Omit = omit,
        started_after: Union[str, datetime] | Omit = omit,
        started_before: Union[str, datetime] | Omit = omit,
        status: Literal["active", "closed"] | Omit = omit,
        user_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ProxyListConnectionsResponse:
        """
        Returns the connection history recorded for this proxy, one item per connection
        (aggregated across the connection's lifetime). Supports filtering on every
        property plus ordering and pagination. Returns 503 when connection history is
        temporarily unavailable.

        Args:
          close_reason: Filter to connections that closed with this reason (closed connections only).

          country: Filter to connections served from this upstream country (ISO 3166-1 alpha-2).

          dst_host: Filter to connections to this destination host (exact match).

          dst_port: Filter to connections to this destination port.

          ended_after: Filter to connections whose last activity was at or after this time (inclusive).

          ended_before: Filter to connections whose last activity was at or before this time
              (inclusive).

          max_bytes_in: Filter to connections with at most this many bytes received from upstream.

          max_bytes_out: Filter to connections with at most this many bytes sent to upstream.

          max_duration_ms: Filter to connections lasting at most this many milliseconds.

          max_total_bytes: Filter to connections with at most this much total traffic (bytesIn + bytesOut).

          min_bytes_in: Filter to connections with at least this many bytes received from upstream.

          min_bytes_out: Filter to connections with at least this many bytes sent to upstream.

          min_duration_ms: Filter to connections lasting at least this many milliseconds.

          min_total_bytes: Filter to connections with at least this much total traffic (bytesIn +
              bytesOut).

          order: Sort direction.

          order_by: Property to order the results by.

          page: Page number (1-based).

          page_size: Number of items per page.

          protocol: Filter to connections of this transport protocol.

          provider: Filter to connections served by this upstream provider identifier.

          session_id: Filter to a single connection by its session id.

          started_after: Filter to connections that started at or after this time (inclusive).

          started_before: Filter to connections that started at or before this time (inclusive).

          status: Filter by connection status.

          user_id: Filter to connections made by this user.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return await self._get(
            path_template("/connect/proxies/{id}/connections", id=id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "close_reason": close_reason,
                        "country": country,
                        "dst_host": dst_host,
                        "dst_port": dst_port,
                        "ended_after": ended_after,
                        "ended_before": ended_before,
                        "max_bytes_in": max_bytes_in,
                        "max_bytes_out": max_bytes_out,
                        "max_duration_ms": max_duration_ms,
                        "max_total_bytes": max_total_bytes,
                        "min_bytes_in": min_bytes_in,
                        "min_bytes_out": min_bytes_out,
                        "min_duration_ms": min_duration_ms,
                        "min_total_bytes": min_total_bytes,
                        "order": order,
                        "order_by": order_by,
                        "page": page,
                        "page_size": page_size,
                        "protocol": protocol,
                        "provider": provider,
                        "session_id": session_id,
                        "started_after": started_after,
                        "started_before": started_before,
                        "status": status,
                        "user_id": user_id,
                    },
                    proxy_list_connections_params.ProxyListConnectionsParams,
                ),
            ),
            cast_to=ProxyListConnectionsResponse,
        )

    async def ping(
        self,
        id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ProxyPingResponse:
        """
        Returns the most recent cached network-latency measurement for the proxy,
        sampled periodically by connecting through the proxy to a fixed target.
        `latency` is null when no measurement is available yet (e.g. the proxy is not
        active, or it has not been sampled since coming online).

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return await self._get(
            path_template("/connect/proxies/{id}/ping", id=id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ProxyPingResponse,
        )

    async def quota(
        self,
        id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ProxyQuotaResponse:
        """
        Answers whether new connections through the proxy are allowed right now, by the
        same check the gateway applies to a SOCKS5 connection. A proxy that is not
        billed by prepaid traffic is always usable. The balance of a prepaid proxy is
        `TRAFFIC_EXHAUSTED` once it is known and used up (`usable: false`). When the
        balance cannot be read, the quota endpoint returns `usable: true` with
        `BALANCE_UNAVAILABLE`. The gateway may still refuse the connection.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return await self._get(
            path_template("/connect/proxies/{id}/quota", id=id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ProxyQuotaResponse,
        )

    async def rotate(
        self,
        id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> ProxyRotateResponse:
        """Moves the proxy to another exit of its pool, so its exit IP changes.

        It never
        lands on an exit the proxy used within the pool's rotation window. Credentials,
        country and type stay the same. Only proxies on a pool with a rotation limit can
        rotate (409 otherwise); rotations are counted per owner per pool over a rolling
        window, and past the limit the call answers 429 with Retry-After. `moved`: the
        proxy uses the new exit now. `acquiring`: the new exit is being set up and the
        proxy switches to it once it is ready, meanwhile it keeps its current exit.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return await self._post(
            path_template("/connect/proxies/{id}/rotate", id=id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=ProxyRotateResponse,
        )


class ProxiesResourceWithRawResponse:
    def __init__(self, proxies: ProxiesResource) -> None:
        self._proxies = proxies

        self.retrieve = to_raw_response_wrapper(
            proxies.retrieve,
        )
        self.update = to_raw_response_wrapper(
            proxies.update,
        )
        self.list = to_raw_response_wrapper(
            proxies.list,
        )
        self.buy = to_raw_response_wrapper(
            proxies.buy,
        )
        self.cancel = to_raw_response_wrapper(
            proxies.cancel,
        )
        self.checkout = to_raw_response_wrapper(
            proxies.checkout,
        )
        self.ensure_healthy = to_raw_response_wrapper(
            proxies.ensure_healthy,
        )
        self.list_connections = to_raw_response_wrapper(
            proxies.list_connections,
        )
        self.ping = to_raw_response_wrapper(
            proxies.ping,
        )
        self.quota = to_raw_response_wrapper(
            proxies.quota,
        )
        self.rotate = to_raw_response_wrapper(
            proxies.rotate,
        )


class AsyncProxiesResourceWithRawResponse:
    def __init__(self, proxies: AsyncProxiesResource) -> None:
        self._proxies = proxies

        self.retrieve = async_to_raw_response_wrapper(
            proxies.retrieve,
        )
        self.update = async_to_raw_response_wrapper(
            proxies.update,
        )
        self.list = async_to_raw_response_wrapper(
            proxies.list,
        )
        self.buy = async_to_raw_response_wrapper(
            proxies.buy,
        )
        self.cancel = async_to_raw_response_wrapper(
            proxies.cancel,
        )
        self.checkout = async_to_raw_response_wrapper(
            proxies.checkout,
        )
        self.ensure_healthy = async_to_raw_response_wrapper(
            proxies.ensure_healthy,
        )
        self.list_connections = async_to_raw_response_wrapper(
            proxies.list_connections,
        )
        self.ping = async_to_raw_response_wrapper(
            proxies.ping,
        )
        self.quota = async_to_raw_response_wrapper(
            proxies.quota,
        )
        self.rotate = async_to_raw_response_wrapper(
            proxies.rotate,
        )


class ProxiesResourceWithStreamingResponse:
    def __init__(self, proxies: ProxiesResource) -> None:
        self._proxies = proxies

        self.retrieve = to_streamed_response_wrapper(
            proxies.retrieve,
        )
        self.update = to_streamed_response_wrapper(
            proxies.update,
        )
        self.list = to_streamed_response_wrapper(
            proxies.list,
        )
        self.buy = to_streamed_response_wrapper(
            proxies.buy,
        )
        self.cancel = to_streamed_response_wrapper(
            proxies.cancel,
        )
        self.checkout = to_streamed_response_wrapper(
            proxies.checkout,
        )
        self.ensure_healthy = to_streamed_response_wrapper(
            proxies.ensure_healthy,
        )
        self.list_connections = to_streamed_response_wrapper(
            proxies.list_connections,
        )
        self.ping = to_streamed_response_wrapper(
            proxies.ping,
        )
        self.quota = to_streamed_response_wrapper(
            proxies.quota,
        )
        self.rotate = to_streamed_response_wrapper(
            proxies.rotate,
        )


class AsyncProxiesResourceWithStreamingResponse:
    def __init__(self, proxies: AsyncProxiesResource) -> None:
        self._proxies = proxies

        self.retrieve = async_to_streamed_response_wrapper(
            proxies.retrieve,
        )
        self.update = async_to_streamed_response_wrapper(
            proxies.update,
        )
        self.list = async_to_streamed_response_wrapper(
            proxies.list,
        )
        self.buy = async_to_streamed_response_wrapper(
            proxies.buy,
        )
        self.cancel = async_to_streamed_response_wrapper(
            proxies.cancel,
        )
        self.checkout = async_to_streamed_response_wrapper(
            proxies.checkout,
        )
        self.ensure_healthy = async_to_streamed_response_wrapper(
            proxies.ensure_healthy,
        )
        self.list_connections = async_to_streamed_response_wrapper(
            proxies.list_connections,
        )
        self.ping = async_to_streamed_response_wrapper(
            proxies.ping,
        )
        self.quota = async_to_streamed_response_wrapper(
            proxies.quota,
        )
        self.rotate = async_to_streamed_response_wrapper(
            proxies.rotate,
        )
