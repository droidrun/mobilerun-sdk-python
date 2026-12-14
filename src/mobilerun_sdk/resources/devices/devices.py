# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import typing_extensions
from typing import List, Union, Optional
from datetime import datetime
from typing_extensions import Literal

import httpx

from .apps import (
    AppsResource,
    AsyncAppsResource,
    AppsResourceWithRawResponse,
    AsyncAppsResourceWithRawResponse,
    AppsResourceWithStreamingResponse,
    AsyncAppsResourceWithStreamingResponse,
)
from .files import (
    FilesResource,
    AsyncFilesResource,
    FilesResourceWithRawResponse,
    AsyncFilesResourceWithRawResponse,
    FilesResourceWithStreamingResponse,
    AsyncFilesResourceWithStreamingResponse,
)
from .kiosk import (
    KioskResource,
    AsyncKioskResource,
    KioskResourceWithRawResponse,
    AsyncKioskResourceWithRawResponse,
    KioskResourceWithStreamingResponse,
    AsyncKioskResourceWithStreamingResponse,
)
from .proxy import (
    ProxyResource,
    AsyncProxyResource,
    ProxyResourceWithRawResponse,
    AsyncProxyResourceWithRawResponse,
    ProxyResourceWithStreamingResponse,
    AsyncProxyResourceWithStreamingResponse,
)
from .state import (
    StateResource,
    AsyncStateResource,
    StateResourceWithRawResponse,
    AsyncStateResourceWithRawResponse,
    StateResourceWithStreamingResponse,
    AsyncStateResourceWithStreamingResponse,
)
from .tasks import (
    TasksResource,
    AsyncTasksResource,
    TasksResourceWithRawResponse,
    AsyncTasksResourceWithRawResponse,
    TasksResourceWithStreamingResponse,
    AsyncTasksResourceWithStreamingResponse,
)
from .number import (
    NumberResource,
    AsyncNumberResource,
    NumberResourceWithRawResponse,
    AsyncNumberResourceWithRawResponse,
    NumberResourceWithStreamingResponse,
    AsyncNumberResourceWithStreamingResponse,
)
from ...types import (
    device_list_params,
    device_reset_params,
    device_create_params,
    device_summary_params,
    device_set_name_params,
    device_terminate_params,
    device_state_history_params,
    device_update_idle_timeout_params,
)
from .actions import (
    ActionsResource,
    AsyncActionsResource,
    ActionsResourceWithRawResponse,
    AsyncActionsResourceWithRawResponse,
    ActionsResourceWithStreamingResponse,
    AsyncActionsResourceWithStreamingResponse,
)
from .browser import (
    BrowserResource,
    AsyncBrowserResource,
    BrowserResourceWithRawResponse,
    AsyncBrowserResourceWithRawResponse,
    BrowserResourceWithStreamingResponse,
    AsyncBrowserResourceWithStreamingResponse,
)
from .profile import (
    ProfileResource,
    AsyncProfileResource,
    ProfileResourceWithRawResponse,
    AsyncProfileResourceWithRawResponse,
    ProfileResourceWithStreamingResponse,
    AsyncProfileResourceWithStreamingResponse,
)
from ..._types import Body, Omit, Query, Headers, NoneType, NotGiven, SequenceNotStr, omit, not_given
from ..._utils import is_given, path_template, maybe_transform, strip_not_given, async_maybe_transform
from .keyboard import (
    KeyboardResource,
    AsyncKeyboardResource,
    KeyboardResourceWithRawResponse,
    AsyncKeyboardResourceWithRawResponse,
    KeyboardResourceWithStreamingResponse,
    AsyncKeyboardResourceWithStreamingResponse,
)
from .language import (
    LanguageResource,
    AsyncLanguageResource,
    LanguageResourceWithRawResponse,
    AsyncLanguageResourceWithRawResponse,
    LanguageResourceWithStreamingResponse,
    AsyncLanguageResourceWithStreamingResponse,
)
from .location import (
    LocationResource,
    AsyncLocationResource,
    LocationResourceWithRawResponse,
    AsyncLocationResourceWithRawResponse,
    LocationResourceWithStreamingResponse,
    AsyncLocationResourceWithStreamingResponse,
)
from .packages import (
    PackagesResource,
    AsyncPackagesResource,
    PackagesResourceWithRawResponse,
    AsyncPackagesResourceWithRawResponse,
    PackagesResourceWithStreamingResponse,
    AsyncPackagesResourceWithStreamingResponse,
)
from .timezone import (
    TimezoneResource,
    AsyncTimezoneResource,
    TimezoneResourceWithRawResponse,
    AsyncTimezoneResourceWithRawResponse,
    TimezoneResourceWithStreamingResponse,
    AsyncTimezoneResourceWithStreamingResponse,
)
from ..._compat import cached_property
from .clipboard import (
    ClipboardResource,
    AsyncClipboardResource,
    ClipboardResourceWithRawResponse,
    AsyncClipboardResourceWithRawResponse,
    ClipboardResourceWithStreamingResponse,
    AsyncClipboardResourceWithStreamingResponse,
)
from .deep_link import (
    DeepLinkResource,
    AsyncDeepLinkResource,
    DeepLinkResourceWithRawResponse,
    AsyncDeepLinkResourceWithRawResponse,
    DeepLinkResourceWithStreamingResponse,
    AsyncDeepLinkResourceWithStreamingResponse,
)
from .esim.esim import (
    EsimResource,
    AsyncEsimResource,
    EsimResourceWithRawResponse,
    AsyncEsimResourceWithRawResponse,
    EsimResourceWithStreamingResponse,
    AsyncEsimResourceWithStreamingResponse,
)
from .recordings import (
    RecordingsResource,
    AsyncRecordingsResource,
    RecordingsResourceWithRawResponse,
    AsyncRecordingsResourceWithRawResponse,
    RecordingsResourceWithStreamingResponse,
    AsyncRecordingsResourceWithStreamingResponse,
)
from ..._resource import SyncAPIResource, AsyncAPIResource
from ..._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from .screenshots import (
    ScreenshotsResource,
    AsyncScreenshotsResource,
    ScreenshotsResourceWithRawResponse,
    AsyncScreenshotsResourceWithRawResponse,
    ScreenshotsResourceWithStreamingResponse,
    AsyncScreenshotsResourceWithStreamingResponse,
)
from .idle_timeout import (
    IdleTimeoutResource,
    AsyncIdleTimeoutResource,
    IdleTimeoutResourceWithRawResponse,
    AsyncIdleTimeoutResourceWithRawResponse,
    IdleTimeoutResourceWithStreamingResponse,
    AsyncIdleTimeoutResourceWithStreamingResponse,
)
from ..._base_client import make_request_options
from .number_bindings import (
    NumberBindingsResource,
    AsyncNumberBindingsResource,
    NumberBindingsResourceWithRawResponse,
    AsyncNumberBindingsResourceWithRawResponse,
    NumberBindingsResourceWithStreamingResponse,
    AsyncNumberBindingsResourceWithStreamingResponse,
)
from .traffic_sessions import (
    TrafficSessionsResource,
    AsyncTrafficSessionsResource,
    TrafficSessionsResourceWithRawResponse,
    AsyncTrafficSessionsResourceWithRawResponse,
    TrafficSessionsResourceWithStreamingResponse,
    AsyncTrafficSessionsResourceWithStreamingResponse,
)
from ...types.device_list_response import DeviceListResponse
from ...types.device_count_response import DeviceCountResponse
from ...types.device_create_response import DeviceCreateResponse
from ...types.shared_params.location import Location
from ...types.device_summary_response import DeviceSummaryResponse
from ...types.device_retrieve_response import DeviceRetrieveResponse
from ...types.device_set_name_response import DeviceSetNameResponse
from ...types.device_wait_ready_response import DeviceWaitReadyResponse
from ...types.device_fingerprint_response import DeviceFingerprintResponse
from ...types.shared_params.device_carrier import DeviceCarrier
from ...types.device_state_history_response import DeviceStateHistoryResponse
from ...types.shared_params.device_identifiers import DeviceIdentifiers
from ...types.device_update_idle_timeout_response import DeviceUpdateIdleTimeoutResponse
from ...types.device_retrieve_capabilities_response import DeviceRetrieveCapabilitiesResponse

__all__ = ["DevicesResource", "AsyncDevicesResource"]


class DevicesResource(SyncAPIResource):
    @cached_property
    def idle_timeout(self) -> IdleTimeoutResource:
        return IdleTimeoutResource(self._client)

    @cached_property
    def actions(self) -> ActionsResource:
        return ActionsResource(self._client)

    @cached_property
    def apps(self) -> AppsResource:
        return AppsResource(self._client)

    @cached_property
    def esim(self) -> EsimResource:
        return EsimResource(self._client)

    @cached_property
    def files(self) -> FilesResource:
        return FilesResource(self._client)

    @cached_property
    def keyboard(self) -> KeyboardResource:
        return KeyboardResource(self._client)

    @cached_property
    def location(self) -> LocationResource:
        return LocationResource(self._client)

    @cached_property
    def packages(self) -> PackagesResource:
        return PackagesResource(self._client)

    @cached_property
    def profile(self) -> ProfileResource:
        return ProfileResource(self._client)

    @cached_property
    def proxy(self) -> ProxyResource:
        return ProxyResource(self._client)

    @cached_property
    def screenshots(self) -> ScreenshotsResource:
        return ScreenshotsResource(self._client)

    @cached_property
    def state(self) -> StateResource:
        return StateResource(self._client)

    @cached_property
    def tasks(self) -> TasksResource:
        return TasksResource(self._client)

    @cached_property
    def clipboard(self) -> ClipboardResource:
        return ClipboardResource(self._client)

    @cached_property
    def timezone(self) -> TimezoneResource:
        return TimezoneResource(self._client)

    @cached_property
    def language(self) -> LanguageResource:
        return LanguageResource(self._client)

    @cached_property
    def deep_link(self) -> DeepLinkResource:
        return DeepLinkResource(self._client)

    @cached_property
    def browser(self) -> BrowserResource:
        return BrowserResource(self._client)

    @cached_property
    def kiosk(self) -> KioskResource:
        return KioskResource(self._client)

    @cached_property
    def recordings(self) -> RecordingsResource:
        return RecordingsResource(self._client)

    @cached_property
    def traffic_sessions(self) -> TrafficSessionsResource:
        return TrafficSessionsResource(self._client)

    @cached_property
    def number(self) -> NumberResource:
        return NumberResource(self._client)

    @cached_property
    def number_bindings(self) -> NumberBindingsResource:
        return NumberBindingsResource(self._client)

    @cached_property
    def with_raw_response(self) -> DevicesResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/droidrun/mobilerun-sdk-python#accessing-raw-response-data-eg-headers
        """
        return DevicesResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> DevicesResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/droidrun/mobilerun-sdk-python#with_streaming_response
        """
        return DevicesResourceWithStreamingResponse(self)

    def create(
        self,
        *,
        billing: Literal["auto", "subscription", "minute"] | Omit = omit,
        query_country: str | Omit = omit,
        device_type: Literal["android_cloud_phone", "ios_phone", "device_slot"] | Omit = omit,
        profile_id: str | Omit = omit,
        template: str | Omit = omit,
        android_version: int | Omit = omit,
        apps: Optional[SequenceNotStr[str]] | Omit = omit,
        carrier: DeviceCarrier | Omit = omit,
        body_country: str | Omit = omit,
        files: Optional[SequenceNotStr[str]] | Omit = omit,
        identifiers: DeviceIdentifiers | Omit = omit,
        locale: str | Omit = omit,
        location: Location | Omit = omit,
        name: str | Omit = omit,
        proxy: device_create_params.Proxy | Omit = omit,
        timezone: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> DeviceCreateResponse:
        """Requests a new device from the specification in the request body.

        Optional query
        parameters select the canonical device type, country, billing mode, and base
        profile. Returns the device, its resolved billing strategy, and its stream
        token.

        Args:
          billing: Billing mode. 'auto' tries subscription first, then minute billing if no
              subscription entitlement exists or all subscription slots are in use, provided
              minute billing is enabled. When subscription billing is disabled, auto uses
              minutes directly. Billing-service failures never trigger fallback.
              'subscription' requires an available subscription slot and never falls back.
              'minute' uses minute billing only, subject to balance and concurrency checks.
              Modes depend on the device type's billing configuration.

          query_country: ISO 3166-1 alpha-2 country code. If omitted the system picks the country with
              the most availability.

          device_type: Device type: android_cloud_phone (cloud Android phone), ios_phone or
              device_slot. Any other value is rejected with 422. Not every device type is
              available for creation; an unavailable type returns DEVICE_TYPE_UNAVAILABLE
              (422).

          profile_id: Profile ID to use as device spec

          template: Optional device template, e.g. onboarding. The device gets the template's
              Android version, preinstalled apps and, if the template sets one, its country,
              and is ready in seconds when a prepared phone is available; otherwise it boots
              with the same setup. Name and proxy still come from this request, and a country
              in the request body overrides the template's. Cannot be combined with profileId,
              apps or androidVersion. Omit it to create from the request alone.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        return self._post(
            "/devices",
            body=maybe_transform(
                {
                    "android_version": android_version,
                    "apps": apps,
                    "carrier": carrier,
                    "body_country": body_country,
                    "files": files,
                    "identifiers": identifiers,
                    "locale": locale,
                    "location": location,
                    "name": name,
                    "proxy": proxy,
                    "timezone": timezone,
                },
                device_create_params.DeviceCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
                query=maybe_transform(
                    {
                        "billing": billing,
                        "query_country": query_country,
                        "device_type": device_type,
                        "profile_id": profile_id,
                        "template": template,
                    },
                    device_create_params.DeviceCreateParams,
                ),
            ),
            cast_to=DeviceCreateResponse,
        )

    def retrieve(
        self,
        device_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> DeviceRetrieveResponse:
        """
        Returns the current state and metadata for a single device, including its
        lifecycle state, type, stream URL, billing strategy, and timestamps. A stream
        token is included while the device is active, but may be omitted when it cannot
        be read at that moment. Refetch the device to obtain the stream token.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not device_id:
            raise ValueError(f"Expected a non-empty value for `device_id` but received {device_id!r}")
        return self._get(
            path_template("/devices/{device_id}", device_id=device_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=DeviceRetrieveResponse,
        )

    def list(
        self,
        *,
        country: str | Omit = omit,
        created_after: Union[str, datetime] | Omit = omit,
        created_before: Union[str, datetime] | Omit = omit,
        created_by: str | Omit = omit,
        mine: bool | Omit = omit,
        name: str | Omit = omit,
        order_by: Literal["id", "createdAt", "updatedAt", "assignedAt", "gridPosition"] | Omit = omit,
        order_by_direction: Literal["asc", "desc"] | Omit = omit,
        page: int | Omit = omit,
        page_size: int | Omit = omit,
        platform: Literal["android", "ios"] | Omit = omit,
        provider_id: str | Omit = omit,
        search: str | Omit = omit,
        state: Optional[
            List[
                Literal[
                    "creating",
                    "assigned",
                    "ready",
                    "rebooting",
                    "migrating",
                    "resetting",
                    "terminated",
                    "maintenance",
                    "stopping",
                    "stopped",
                    "unknown",
                ]
            ]
        ]
        | Omit = omit,
        type: Literal["android_cloud_phone", "ios_phone", "device_slot"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> DeviceListResponse:
        """
        Returns a paginated list of the user's devices along with pagination metadata.
        By default every device except terminated and unknown-state ones is listed,
        including stopped and maintenance devices; narrow with e.g. `state=ready` or
        `state=stopped,maintenance`, and pass `state=terminated` or `state=unknown` to
        see those.

        Args:
          created_after: Include devices created at or after this RFC3339 timestamp.

          created_before: Include devices created before this RFC3339 timestamp (exclusive). Must be later
              than createdAfter when both are set.

          created_by: Filter to devices created by this user id. Mutually exclusive with mine.

          mine: When true, only return devices created by the authenticated caller.

          platform: Filter by the device's platform as served in the platform field.

          search: Case-insensitive search: matches devices whose name contains the term or whose
              ID starts with it. Combined with all other filters.

          state: Filter by current device state. Comma-separated (state=ready,stopped). Defaults
              to every state except terminated and unknown, so stopping, stopped and
              maintenance devices are listed; pass state=terminated or state=unknown to see
              those.

          type: Filter by device type.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get(
            "/devices",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "country": country,
                        "created_after": created_after,
                        "created_before": created_before,
                        "created_by": created_by,
                        "mine": mine,
                        "name": name,
                        "order_by": order_by,
                        "order_by_direction": order_by_direction,
                        "page": page,
                        "page_size": page_size,
                        "platform": platform,
                        "provider_id": provider_id,
                        "search": search,
                        "state": state,
                        "type": type,
                    },
                    device_list_params.DeviceListParams,
                ),
            ),
            cast_to=DeviceListResponse,
        )

    @typing_extensions.deprecated("deprecated")
    def count(
        self,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> DeviceCountResponse:
        """Deprecated: use GET /devices/summary instead.

        Returns the number of active
        claimed devices for the user, broken down by device type, in the legacy response
        shape.
        """
        return self._get(
            "/devices/count",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=DeviceCountResponse,
        )

    def fingerprint(
        self,
        device_id: str,
        *,
        x_device_display_id: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> DeviceFingerprintResponse:
        """
        Returns a live snapshot of the device profile that apps on the device see,
        including model, display, identifiers, and carrier. Devices without fingerprint
        support return an unsupported-feature error.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not device_id:
            raise ValueError(f"Expected a non-empty value for `device_id` but received {device_id!r}")
        extra_headers = {
            **strip_not_given(
                {"X-Device-Display-ID": str(x_device_display_id) if is_given(x_device_display_id) else not_given}
            ),
            **(extra_headers or {}),
        }
        return self._get(
            path_template("/devices/{device_id}/fingerprint", device_id=device_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=DeviceFingerprintResponse,
        )

    def reboot(
        self,
        device_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> None:
        """Triggers a reboot of the device.

        The device transitions through its reboot
        lifecycle and becomes ready again once the restart completes. Only devices whose
        capabilities report `reboot=true` can be rebooted. Personal (BYOD) devices
        cannot be rebooted remotely: the request is refused with 400
        `DEVICE_TOOL_UNSUPPORTED` and nothing happens on the device.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not device_id:
            raise ValueError(f"Expected a non-empty value for `device_id` but received {device_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._post(
            path_template("/devices/{device_id}/reboot", device_id=device_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=NoneType,
        )

    def reset(
        self,
        device_id: str,
        *,
        mode: Literal["full", "identity"] | Omit = omit,
        preserve: Optional[List[Literal["proxy", "location", "locale", "timezone"]]] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> None:
        """Resets the device.

        `mode` selects what is erased: `full` (factory reset: apps,
        accounts, storage, new identity) or `identity` (new fingerprint, apps and data
        kept). Without `mode` the reset is `full`, or `identity` on devices with
        `factoryReset=false`. A mode or `preserve` value the device does not support is
        refused with 400 `DEVICE_TOOL_UNSUPPORTED`. `preserve` restores the latest
        proxy, location, locale or timezone set through the API after the reset; omitted
        or empty preserves nothing. The device becomes ready again after the reset.

        Args:
          mode: What to erase. full: factory reset — erases the user data (apps, accounts,
              storage) and gives the device a new identity. identity: new device fingerprint,
              apps and data are kept. When omitted: full, or identity on devices whose
              capabilities report factoryReset=false.

          preserve: Device configuration to restore after the reset: the latest value set through
              the API. Omitted, null or empty preserves nothing.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not device_id:
            raise ValueError(f"Expected a non-empty value for `device_id` but received {device_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._post(
            path_template("/devices/{device_id}/reset", device_id=device_id),
            body=maybe_transform(
                {
                    "mode": mode,
                    "preserve": preserve,
                },
                device_reset_params.DeviceResetParams,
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

    def resume(
        self,
        device_id: str,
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
        Wakes a parked (`stopped`) device: it first checks that the device can run
        again, then the same device starts and per-minute billing resumes. A device
        still stopping (state `stopping`) is refused with 409 DEVICE_PARKING; retry once
        it is `stopped`. A device held in maintenance is refused with 409
        `DEVICE_IN_MAINTENANCE`; only an operator exits maintenance. Unsupported intents
        return 400 DEVICE_TOOL_UNSUPPORTED.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not device_id:
            raise ValueError(f"Expected a non-empty value for `device_id` but received {device_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._post(
            path_template("/devices/{device_id}/resume", device_id=device_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=NoneType,
        )

    def retrieve_capabilities(
        self,
        device_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> DeviceRetrieveCapabilitiesResponse:
        """Returns the set of capabilities supported by this device.

        Used to determine
        which tools and features are available for the device.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not device_id:
            raise ValueError(f"Expected a non-empty value for `device_id` but received {device_id!r}")
        return self._get(
            path_template("/devices/{device_id}/capabilities", device_id=device_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=DeviceRetrieveCapabilitiesResponse,
        )

    def set_name(
        self,
        device_id: str,
        *,
        name: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> DeviceSetNameResponse:
        """
        Sets the display name for a device from the name in the request body and returns
        the updated device.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not device_id:
            raise ValueError(f"Expected a non-empty value for `device_id` but received {device_id!r}")
        return self._put(
            path_template("/devices/{device_id}/name", device_id=device_id),
            body=maybe_transform({"name": name}, device_set_name_params.DeviceSetNameParams),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=DeviceSetNameResponse,
        )

    def state_history(
        self,
        *,
        from_: Union[str, datetime],
        to: Union[str, datetime],
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> DeviceStateHistoryResponse:
        """
        Returns state intervals and availability for the current owner within a window
        of up to 90 days.

        Args:
          from_: Inclusive history window start.

          to: Exclusive history window end.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get(
            "/devices/state-history",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "from_": from_,
                        "to": to,
                    },
                    device_state_history_params.DeviceStateHistoryParams,
                ),
            ),
            cast_to=DeviceStateHistoryResponse,
        )

    def stop(
        self,
        device_id: str,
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
        Parks the device: its data, apps and identity are kept, but nothing runs and
        nothing is billed until it is resumed. Hosted subscription devices refuse a new
        park with 400 DEVICE_TOOL_UNSUPPORTED. Stop remains available for cleanup when
        the device already targets stopped. Other devices require stop support;
        unsupported intents return 400 DEVICE_TOOL_UNSUPPORTED. A customer stop is
        refused with 409 DEVICE_PROVISIONING while the device is starting, resuming
        (including while waiting for free capacity), or recovering after a reboot, reset
        or self-heal; retry once it is `ready`.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not device_id:
            raise ValueError(f"Expected a non-empty value for `device_id` but received {device_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._post(
            path_template("/devices/{device_id}/stop", device_id=device_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=NoneType,
        )

    def summary(
        self,
        *,
        state: Optional[
            List[
                Literal[
                    "creating",
                    "assigned",
                    "ready",
                    "rebooting",
                    "migrating",
                    "resetting",
                    "terminated",
                    "maintenance",
                    "stopping",
                    "stopped",
                    "unknown",
                ]
            ]
        ]
        | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> DeviceSummaryResponse:
        """
        Returns the total number of the user's devices and counts grouped by current
        state and device type.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get(
            "/devices/summary",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform({"state": state}, device_summary_params.DeviceSummaryParams),
            ),
            cast_to=DeviceSummaryResponse,
        )

    def terminate(
        self,
        device_id: str,
        *,
        previous_device_id: str | Omit = omit,
        terminate_at: Union[str, datetime] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> None:
        """Terminates the device and releases its resources.

        For a personal (BYOD) device
        the owner (API key or user) can instead remove the phone from the account so
        anyone can pair it again; the phone must be disconnected first, otherwise the
        request is rejected with 409 BYOD_DEVICE_CONNECTED. Other subscription-billed
        devices cannot be terminated with this request; it is rejected with 403
        FORBIDDEN: Subscription devices are managed through subscription cancellation.
        This includes owner requests that set `terminateAt` or `previousDeviceId`. Those
        body fields are reserved for internal use; owner requests on other devices that
        set them are rejected with 401.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not device_id:
            raise ValueError(f"Expected a non-empty value for `device_id` but received {device_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._delete(
            path_template("/devices/{device_id}", device_id=device_id),
            body=maybe_transform(
                {
                    "previous_device_id": previous_device_id,
                    "terminate_at": terminate_at,
                },
                device_terminate_params.DeviceTerminateParams,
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

    def update_idle_timeout(
        self,
        device_id: str,
        *,
        minutes: Optional[int],
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> DeviceUpdateIdleTimeoutResponse:
        """
        Sets the device's own idle stop setting and returns the updated device.
        `minutes` between 5 and 240 sets a custom timeout; `0` turns the idle timer off
        for this device; `null` removes the device's own setting, so the workspace
        setting (PUT /devices/idle-timeout) applies, and without one the platform
        default (a pay-as-you-go device that can be stopped stops after that; other
        devices have no timer). The order is device, workspace, platform default. Other
        values return 422. While a timer is on, the device is stopped automatically
        (state `stopped`, `stopReason` `IDLE_TIMEOUT`) once it has had no client
        activity for longer than that: API tool calls, open
        stream/adb/browser/frida/port connections and a held lease all count as
        activity, reading device state does not. Setting a custom timeout requires a
        device whose capabilities report stop=true, otherwise 409; `0` and `null` are
        always allowed. The response's `idleTimeoutMinutes` is the effective timeout.

        Args:
          minutes:
              Minutes without client activity after which the device is stopped automatically:
              5 to 240 sets a custom timeout, 0 turns the idle timer off for this device, null
              removes the device's own setting, so the workspace setting applies (PUT
              /devices/idle-timeout), and without one the platform default (if any). 1 to 4
              are rejected.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not device_id:
            raise ValueError(f"Expected a non-empty value for `device_id` but received {device_id!r}")
        return self._put(
            path_template("/devices/{device_id}/idle-timeout", device_id=device_id),
            body=maybe_transform({"minutes": minutes}, device_update_idle_timeout_params.DeviceUpdateIdleTimeoutParams),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=DeviceUpdateIdleTimeoutResponse,
        )

    def wait_ready(
        self,
        device_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> DeviceWaitReadyResponse:
        """
        Blocks until the device reaches the ready state, then returns the same payload
        as Get device info. The call returns early with an error if the wait is
        cancelled or times out.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not device_id:
            raise ValueError(f"Expected a non-empty value for `device_id` but received {device_id!r}")
        return self._get(
            path_template("/devices/{device_id}/wait", device_id=device_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=DeviceWaitReadyResponse,
        )


class AsyncDevicesResource(AsyncAPIResource):
    @cached_property
    def idle_timeout(self) -> AsyncIdleTimeoutResource:
        return AsyncIdleTimeoutResource(self._client)

    @cached_property
    def actions(self) -> AsyncActionsResource:
        return AsyncActionsResource(self._client)

    @cached_property
    def apps(self) -> AsyncAppsResource:
        return AsyncAppsResource(self._client)

    @cached_property
    def esim(self) -> AsyncEsimResource:
        return AsyncEsimResource(self._client)

    @cached_property
    def files(self) -> AsyncFilesResource:
        return AsyncFilesResource(self._client)

    @cached_property
    def keyboard(self) -> AsyncKeyboardResource:
        return AsyncKeyboardResource(self._client)

    @cached_property
    def location(self) -> AsyncLocationResource:
        return AsyncLocationResource(self._client)

    @cached_property
    def packages(self) -> AsyncPackagesResource:
        return AsyncPackagesResource(self._client)

    @cached_property
    def profile(self) -> AsyncProfileResource:
        return AsyncProfileResource(self._client)

    @cached_property
    def proxy(self) -> AsyncProxyResource:
        return AsyncProxyResource(self._client)

    @cached_property
    def screenshots(self) -> AsyncScreenshotsResource:
        return AsyncScreenshotsResource(self._client)

    @cached_property
    def state(self) -> AsyncStateResource:
        return AsyncStateResource(self._client)

    @cached_property
    def tasks(self) -> AsyncTasksResource:
        return AsyncTasksResource(self._client)

    @cached_property
    def clipboard(self) -> AsyncClipboardResource:
        return AsyncClipboardResource(self._client)

    @cached_property
    def timezone(self) -> AsyncTimezoneResource:
        return AsyncTimezoneResource(self._client)

    @cached_property
    def language(self) -> AsyncLanguageResource:
        return AsyncLanguageResource(self._client)

    @cached_property
    def deep_link(self) -> AsyncDeepLinkResource:
        return AsyncDeepLinkResource(self._client)

    @cached_property
    def browser(self) -> AsyncBrowserResource:
        return AsyncBrowserResource(self._client)

    @cached_property
    def kiosk(self) -> AsyncKioskResource:
        return AsyncKioskResource(self._client)

    @cached_property
    def recordings(self) -> AsyncRecordingsResource:
        return AsyncRecordingsResource(self._client)

    @cached_property
    def traffic_sessions(self) -> AsyncTrafficSessionsResource:
        return AsyncTrafficSessionsResource(self._client)

    @cached_property
    def number(self) -> AsyncNumberResource:
        return AsyncNumberResource(self._client)

    @cached_property
    def number_bindings(self) -> AsyncNumberBindingsResource:
        return AsyncNumberBindingsResource(self._client)

    @cached_property
    def with_raw_response(self) -> AsyncDevicesResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/droidrun/mobilerun-sdk-python#accessing-raw-response-data-eg-headers
        """
        return AsyncDevicesResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncDevicesResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/droidrun/mobilerun-sdk-python#with_streaming_response
        """
        return AsyncDevicesResourceWithStreamingResponse(self)

    async def create(
        self,
        *,
        billing: Literal["auto", "subscription", "minute"] | Omit = omit,
        query_country: str | Omit = omit,
        device_type: Literal["android_cloud_phone", "ios_phone", "device_slot"] | Omit = omit,
        profile_id: str | Omit = omit,
        template: str | Omit = omit,
        android_version: int | Omit = omit,
        apps: Optional[SequenceNotStr[str]] | Omit = omit,
        carrier: DeviceCarrier | Omit = omit,
        body_country: str | Omit = omit,
        files: Optional[SequenceNotStr[str]] | Omit = omit,
        identifiers: DeviceIdentifiers | Omit = omit,
        locale: str | Omit = omit,
        location: Location | Omit = omit,
        name: str | Omit = omit,
        proxy: device_create_params.Proxy | Omit = omit,
        timezone: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> DeviceCreateResponse:
        """Requests a new device from the specification in the request body.

        Optional query
        parameters select the canonical device type, country, billing mode, and base
        profile. Returns the device, its resolved billing strategy, and its stream
        token.

        Args:
          billing: Billing mode. 'auto' tries subscription first, then minute billing if no
              subscription entitlement exists or all subscription slots are in use, provided
              minute billing is enabled. When subscription billing is disabled, auto uses
              minutes directly. Billing-service failures never trigger fallback.
              'subscription' requires an available subscription slot and never falls back.
              'minute' uses minute billing only, subject to balance and concurrency checks.
              Modes depend on the device type's billing configuration.

          query_country: ISO 3166-1 alpha-2 country code. If omitted the system picks the country with
              the most availability.

          device_type: Device type: android_cloud_phone (cloud Android phone), ios_phone or
              device_slot. Any other value is rejected with 422. Not every device type is
              available for creation; an unavailable type returns DEVICE_TYPE_UNAVAILABLE
              (422).

          profile_id: Profile ID to use as device spec

          template: Optional device template, e.g. onboarding. The device gets the template's
              Android version, preinstalled apps and, if the template sets one, its country,
              and is ready in seconds when a prepared phone is available; otherwise it boots
              with the same setup. Name and proxy still come from this request, and a country
              in the request body overrides the template's. Cannot be combined with profileId,
              apps or androidVersion. Omit it to create from the request alone.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        return await self._post(
            "/devices",
            body=await async_maybe_transform(
                {
                    "android_version": android_version,
                    "apps": apps,
                    "carrier": carrier,
                    "body_country": body_country,
                    "files": files,
                    "identifiers": identifiers,
                    "locale": locale,
                    "location": location,
                    "name": name,
                    "proxy": proxy,
                    "timezone": timezone,
                },
                device_create_params.DeviceCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
                query=await async_maybe_transform(
                    {
                        "billing": billing,
                        "query_country": query_country,
                        "device_type": device_type,
                        "profile_id": profile_id,
                        "template": template,
                    },
                    device_create_params.DeviceCreateParams,
                ),
            ),
            cast_to=DeviceCreateResponse,
        )

    async def retrieve(
        self,
        device_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> DeviceRetrieveResponse:
        """
        Returns the current state and metadata for a single device, including its
        lifecycle state, type, stream URL, billing strategy, and timestamps. A stream
        token is included while the device is active, but may be omitted when it cannot
        be read at that moment. Refetch the device to obtain the stream token.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not device_id:
            raise ValueError(f"Expected a non-empty value for `device_id` but received {device_id!r}")
        return await self._get(
            path_template("/devices/{device_id}", device_id=device_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=DeviceRetrieveResponse,
        )

    async def list(
        self,
        *,
        country: str | Omit = omit,
        created_after: Union[str, datetime] | Omit = omit,
        created_before: Union[str, datetime] | Omit = omit,
        created_by: str | Omit = omit,
        mine: bool | Omit = omit,
        name: str | Omit = omit,
        order_by: Literal["id", "createdAt", "updatedAt", "assignedAt", "gridPosition"] | Omit = omit,
        order_by_direction: Literal["asc", "desc"] | Omit = omit,
        page: int | Omit = omit,
        page_size: int | Omit = omit,
        platform: Literal["android", "ios"] | Omit = omit,
        provider_id: str | Omit = omit,
        search: str | Omit = omit,
        state: Optional[
            List[
                Literal[
                    "creating",
                    "assigned",
                    "ready",
                    "rebooting",
                    "migrating",
                    "resetting",
                    "terminated",
                    "maintenance",
                    "stopping",
                    "stopped",
                    "unknown",
                ]
            ]
        ]
        | Omit = omit,
        type: Literal["android_cloud_phone", "ios_phone", "device_slot"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> DeviceListResponse:
        """
        Returns a paginated list of the user's devices along with pagination metadata.
        By default every device except terminated and unknown-state ones is listed,
        including stopped and maintenance devices; narrow with e.g. `state=ready` or
        `state=stopped,maintenance`, and pass `state=terminated` or `state=unknown` to
        see those.

        Args:
          created_after: Include devices created at or after this RFC3339 timestamp.

          created_before: Include devices created before this RFC3339 timestamp (exclusive). Must be later
              than createdAfter when both are set.

          created_by: Filter to devices created by this user id. Mutually exclusive with mine.

          mine: When true, only return devices created by the authenticated caller.

          platform: Filter by the device's platform as served in the platform field.

          search: Case-insensitive search: matches devices whose name contains the term or whose
              ID starts with it. Combined with all other filters.

          state: Filter by current device state. Comma-separated (state=ready,stopped). Defaults
              to every state except terminated and unknown, so stopping, stopped and
              maintenance devices are listed; pass state=terminated or state=unknown to see
              those.

          type: Filter by device type.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._get(
            "/devices",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "country": country,
                        "created_after": created_after,
                        "created_before": created_before,
                        "created_by": created_by,
                        "mine": mine,
                        "name": name,
                        "order_by": order_by,
                        "order_by_direction": order_by_direction,
                        "page": page,
                        "page_size": page_size,
                        "platform": platform,
                        "provider_id": provider_id,
                        "search": search,
                        "state": state,
                        "type": type,
                    },
                    device_list_params.DeviceListParams,
                ),
            ),
            cast_to=DeviceListResponse,
        )

    @typing_extensions.deprecated("deprecated")
    async def count(
        self,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> DeviceCountResponse:
        """Deprecated: use GET /devices/summary instead.

        Returns the number of active
        claimed devices for the user, broken down by device type, in the legacy response
        shape.
        """
        return await self._get(
            "/devices/count",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=DeviceCountResponse,
        )

    async def fingerprint(
        self,
        device_id: str,
        *,
        x_device_display_id: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> DeviceFingerprintResponse:
        """
        Returns a live snapshot of the device profile that apps on the device see,
        including model, display, identifiers, and carrier. Devices without fingerprint
        support return an unsupported-feature error.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not device_id:
            raise ValueError(f"Expected a non-empty value for `device_id` but received {device_id!r}")
        extra_headers = {
            **strip_not_given(
                {"X-Device-Display-ID": str(x_device_display_id) if is_given(x_device_display_id) else not_given}
            ),
            **(extra_headers or {}),
        }
        return await self._get(
            path_template("/devices/{device_id}/fingerprint", device_id=device_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=DeviceFingerprintResponse,
        )

    async def reboot(
        self,
        device_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> None:
        """Triggers a reboot of the device.

        The device transitions through its reboot
        lifecycle and becomes ready again once the restart completes. Only devices whose
        capabilities report `reboot=true` can be rebooted. Personal (BYOD) devices
        cannot be rebooted remotely: the request is refused with 400
        `DEVICE_TOOL_UNSUPPORTED` and nothing happens on the device.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not device_id:
            raise ValueError(f"Expected a non-empty value for `device_id` but received {device_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._post(
            path_template("/devices/{device_id}/reboot", device_id=device_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=NoneType,
        )

    async def reset(
        self,
        device_id: str,
        *,
        mode: Literal["full", "identity"] | Omit = omit,
        preserve: Optional[List[Literal["proxy", "location", "locale", "timezone"]]] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> None:
        """Resets the device.

        `mode` selects what is erased: `full` (factory reset: apps,
        accounts, storage, new identity) or `identity` (new fingerprint, apps and data
        kept). Without `mode` the reset is `full`, or `identity` on devices with
        `factoryReset=false`. A mode or `preserve` value the device does not support is
        refused with 400 `DEVICE_TOOL_UNSUPPORTED`. `preserve` restores the latest
        proxy, location, locale or timezone set through the API after the reset; omitted
        or empty preserves nothing. The device becomes ready again after the reset.

        Args:
          mode: What to erase. full: factory reset — erases the user data (apps, accounts,
              storage) and gives the device a new identity. identity: new device fingerprint,
              apps and data are kept. When omitted: full, or identity on devices whose
              capabilities report factoryReset=false.

          preserve: Device configuration to restore after the reset: the latest value set through
              the API. Omitted, null or empty preserves nothing.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not device_id:
            raise ValueError(f"Expected a non-empty value for `device_id` but received {device_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._post(
            path_template("/devices/{device_id}/reset", device_id=device_id),
            body=await async_maybe_transform(
                {
                    "mode": mode,
                    "preserve": preserve,
                },
                device_reset_params.DeviceResetParams,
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

    async def resume(
        self,
        device_id: str,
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
        Wakes a parked (`stopped`) device: it first checks that the device can run
        again, then the same device starts and per-minute billing resumes. A device
        still stopping (state `stopping`) is refused with 409 DEVICE_PARKING; retry once
        it is `stopped`. A device held in maintenance is refused with 409
        `DEVICE_IN_MAINTENANCE`; only an operator exits maintenance. Unsupported intents
        return 400 DEVICE_TOOL_UNSUPPORTED.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not device_id:
            raise ValueError(f"Expected a non-empty value for `device_id` but received {device_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._post(
            path_template("/devices/{device_id}/resume", device_id=device_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=NoneType,
        )

    async def retrieve_capabilities(
        self,
        device_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> DeviceRetrieveCapabilitiesResponse:
        """Returns the set of capabilities supported by this device.

        Used to determine
        which tools and features are available for the device.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not device_id:
            raise ValueError(f"Expected a non-empty value for `device_id` but received {device_id!r}")
        return await self._get(
            path_template("/devices/{device_id}/capabilities", device_id=device_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=DeviceRetrieveCapabilitiesResponse,
        )

    async def set_name(
        self,
        device_id: str,
        *,
        name: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> DeviceSetNameResponse:
        """
        Sets the display name for a device from the name in the request body and returns
        the updated device.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not device_id:
            raise ValueError(f"Expected a non-empty value for `device_id` but received {device_id!r}")
        return await self._put(
            path_template("/devices/{device_id}/name", device_id=device_id),
            body=await async_maybe_transform({"name": name}, device_set_name_params.DeviceSetNameParams),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=DeviceSetNameResponse,
        )

    async def state_history(
        self,
        *,
        from_: Union[str, datetime],
        to: Union[str, datetime],
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> DeviceStateHistoryResponse:
        """
        Returns state intervals and availability for the current owner within a window
        of up to 90 days.

        Args:
          from_: Inclusive history window start.

          to: Exclusive history window end.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._get(
            "/devices/state-history",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "from_": from_,
                        "to": to,
                    },
                    device_state_history_params.DeviceStateHistoryParams,
                ),
            ),
            cast_to=DeviceStateHistoryResponse,
        )

    async def stop(
        self,
        device_id: str,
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
        Parks the device: its data, apps and identity are kept, but nothing runs and
        nothing is billed until it is resumed. Hosted subscription devices refuse a new
        park with 400 DEVICE_TOOL_UNSUPPORTED. Stop remains available for cleanup when
        the device already targets stopped. Other devices require stop support;
        unsupported intents return 400 DEVICE_TOOL_UNSUPPORTED. A customer stop is
        refused with 409 DEVICE_PROVISIONING while the device is starting, resuming
        (including while waiting for free capacity), or recovering after a reboot, reset
        or self-heal; retry once it is `ready`.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not device_id:
            raise ValueError(f"Expected a non-empty value for `device_id` but received {device_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._post(
            path_template("/devices/{device_id}/stop", device_id=device_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=NoneType,
        )

    async def summary(
        self,
        *,
        state: Optional[
            List[
                Literal[
                    "creating",
                    "assigned",
                    "ready",
                    "rebooting",
                    "migrating",
                    "resetting",
                    "terminated",
                    "maintenance",
                    "stopping",
                    "stopped",
                    "unknown",
                ]
            ]
        ]
        | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> DeviceSummaryResponse:
        """
        Returns the total number of the user's devices and counts grouped by current
        state and device type.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._get(
            "/devices/summary",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform({"state": state}, device_summary_params.DeviceSummaryParams),
            ),
            cast_to=DeviceSummaryResponse,
        )

    async def terminate(
        self,
        device_id: str,
        *,
        previous_device_id: str | Omit = omit,
        terminate_at: Union[str, datetime] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> None:
        """Terminates the device and releases its resources.

        For a personal (BYOD) device
        the owner (API key or user) can instead remove the phone from the account so
        anyone can pair it again; the phone must be disconnected first, otherwise the
        request is rejected with 409 BYOD_DEVICE_CONNECTED. Other subscription-billed
        devices cannot be terminated with this request; it is rejected with 403
        FORBIDDEN: Subscription devices are managed through subscription cancellation.
        This includes owner requests that set `terminateAt` or `previousDeviceId`. Those
        body fields are reserved for internal use; owner requests on other devices that
        set them are rejected with 401.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not device_id:
            raise ValueError(f"Expected a non-empty value for `device_id` but received {device_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._delete(
            path_template("/devices/{device_id}", device_id=device_id),
            body=await async_maybe_transform(
                {
                    "previous_device_id": previous_device_id,
                    "terminate_at": terminate_at,
                },
                device_terminate_params.DeviceTerminateParams,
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

    async def update_idle_timeout(
        self,
        device_id: str,
        *,
        minutes: Optional[int],
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> DeviceUpdateIdleTimeoutResponse:
        """
        Sets the device's own idle stop setting and returns the updated device.
        `minutes` between 5 and 240 sets a custom timeout; `0` turns the idle timer off
        for this device; `null` removes the device's own setting, so the workspace
        setting (PUT /devices/idle-timeout) applies, and without one the platform
        default (a pay-as-you-go device that can be stopped stops after that; other
        devices have no timer). The order is device, workspace, platform default. Other
        values return 422. While a timer is on, the device is stopped automatically
        (state `stopped`, `stopReason` `IDLE_TIMEOUT`) once it has had no client
        activity for longer than that: API tool calls, open
        stream/adb/browser/frida/port connections and a held lease all count as
        activity, reading device state does not. Setting a custom timeout requires a
        device whose capabilities report stop=true, otherwise 409; `0` and `null` are
        always allowed. The response's `idleTimeoutMinutes` is the effective timeout.

        Args:
          minutes:
              Minutes without client activity after which the device is stopped automatically:
              5 to 240 sets a custom timeout, 0 turns the idle timer off for this device, null
              removes the device's own setting, so the workspace setting applies (PUT
              /devices/idle-timeout), and without one the platform default (if any). 1 to 4
              are rejected.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not device_id:
            raise ValueError(f"Expected a non-empty value for `device_id` but received {device_id!r}")
        return await self._put(
            path_template("/devices/{device_id}/idle-timeout", device_id=device_id),
            body=await async_maybe_transform(
                {"minutes": minutes}, device_update_idle_timeout_params.DeviceUpdateIdleTimeoutParams
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=DeviceUpdateIdleTimeoutResponse,
        )

    async def wait_ready(
        self,
        device_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> DeviceWaitReadyResponse:
        """
        Blocks until the device reaches the ready state, then returns the same payload
        as Get device info. The call returns early with an error if the wait is
        cancelled or times out.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not device_id:
            raise ValueError(f"Expected a non-empty value for `device_id` but received {device_id!r}")
        return await self._get(
            path_template("/devices/{device_id}/wait", device_id=device_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=DeviceWaitReadyResponse,
        )


class DevicesResourceWithRawResponse:
    def __init__(self, devices: DevicesResource) -> None:
        self._devices = devices

        self.create = to_raw_response_wrapper(
            devices.create,
        )
        self.retrieve = to_raw_response_wrapper(
            devices.retrieve,
        )
        self.list = to_raw_response_wrapper(
            devices.list,
        )
        self.count = (  # pyright: ignore[reportDeprecated]
            to_raw_response_wrapper(
                devices.count,  # pyright: ignore[reportDeprecated],
            )
        )
        self.fingerprint = to_raw_response_wrapper(
            devices.fingerprint,
        )
        self.reboot = to_raw_response_wrapper(
            devices.reboot,
        )
        self.reset = to_raw_response_wrapper(
            devices.reset,
        )
        self.resume = to_raw_response_wrapper(
            devices.resume,
        )
        self.retrieve_capabilities = to_raw_response_wrapper(
            devices.retrieve_capabilities,
        )
        self.set_name = to_raw_response_wrapper(
            devices.set_name,
        )
        self.state_history = to_raw_response_wrapper(
            devices.state_history,
        )
        self.stop = to_raw_response_wrapper(
            devices.stop,
        )
        self.summary = to_raw_response_wrapper(
            devices.summary,
        )
        self.terminate = to_raw_response_wrapper(
            devices.terminate,
        )
        self.update_idle_timeout = to_raw_response_wrapper(
            devices.update_idle_timeout,
        )
        self.wait_ready = to_raw_response_wrapper(
            devices.wait_ready,
        )

    @cached_property
    def idle_timeout(self) -> IdleTimeoutResourceWithRawResponse:
        return IdleTimeoutResourceWithRawResponse(self._devices.idle_timeout)

    @cached_property
    def actions(self) -> ActionsResourceWithRawResponse:
        return ActionsResourceWithRawResponse(self._devices.actions)

    @cached_property
    def apps(self) -> AppsResourceWithRawResponse:
        return AppsResourceWithRawResponse(self._devices.apps)

    @cached_property
    def esim(self) -> EsimResourceWithRawResponse:
        return EsimResourceWithRawResponse(self._devices.esim)

    @cached_property
    def files(self) -> FilesResourceWithRawResponse:
        return FilesResourceWithRawResponse(self._devices.files)

    @cached_property
    def keyboard(self) -> KeyboardResourceWithRawResponse:
        return KeyboardResourceWithRawResponse(self._devices.keyboard)

    @cached_property
    def location(self) -> LocationResourceWithRawResponse:
        return LocationResourceWithRawResponse(self._devices.location)

    @cached_property
    def packages(self) -> PackagesResourceWithRawResponse:
        return PackagesResourceWithRawResponse(self._devices.packages)

    @cached_property
    def profile(self) -> ProfileResourceWithRawResponse:
        return ProfileResourceWithRawResponse(self._devices.profile)

    @cached_property
    def proxy(self) -> ProxyResourceWithRawResponse:
        return ProxyResourceWithRawResponse(self._devices.proxy)

    @cached_property
    def screenshots(self) -> ScreenshotsResourceWithRawResponse:
        return ScreenshotsResourceWithRawResponse(self._devices.screenshots)

    @cached_property
    def state(self) -> StateResourceWithRawResponse:
        return StateResourceWithRawResponse(self._devices.state)

    @cached_property
    def tasks(self) -> TasksResourceWithRawResponse:
        return TasksResourceWithRawResponse(self._devices.tasks)

    @cached_property
    def clipboard(self) -> ClipboardResourceWithRawResponse:
        return ClipboardResourceWithRawResponse(self._devices.clipboard)

    @cached_property
    def timezone(self) -> TimezoneResourceWithRawResponse:
        return TimezoneResourceWithRawResponse(self._devices.timezone)

    @cached_property
    def language(self) -> LanguageResourceWithRawResponse:
        return LanguageResourceWithRawResponse(self._devices.language)

    @cached_property
    def deep_link(self) -> DeepLinkResourceWithRawResponse:
        return DeepLinkResourceWithRawResponse(self._devices.deep_link)

    @cached_property
    def browser(self) -> BrowserResourceWithRawResponse:
        return BrowserResourceWithRawResponse(self._devices.browser)

    @cached_property
    def kiosk(self) -> KioskResourceWithRawResponse:
        return KioskResourceWithRawResponse(self._devices.kiosk)

    @cached_property
    def recordings(self) -> RecordingsResourceWithRawResponse:
        return RecordingsResourceWithRawResponse(self._devices.recordings)

    @cached_property
    def traffic_sessions(self) -> TrafficSessionsResourceWithRawResponse:
        return TrafficSessionsResourceWithRawResponse(self._devices.traffic_sessions)

    @cached_property
    def number(self) -> NumberResourceWithRawResponse:
        return NumberResourceWithRawResponse(self._devices.number)

    @cached_property
    def number_bindings(self) -> NumberBindingsResourceWithRawResponse:
        return NumberBindingsResourceWithRawResponse(self._devices.number_bindings)


class AsyncDevicesResourceWithRawResponse:
    def __init__(self, devices: AsyncDevicesResource) -> None:
        self._devices = devices

        self.create = async_to_raw_response_wrapper(
            devices.create,
        )
        self.retrieve = async_to_raw_response_wrapper(
            devices.retrieve,
        )
        self.list = async_to_raw_response_wrapper(
            devices.list,
        )
        self.count = (  # pyright: ignore[reportDeprecated]
            async_to_raw_response_wrapper(
                devices.count,  # pyright: ignore[reportDeprecated],
            )
        )
        self.fingerprint = async_to_raw_response_wrapper(
            devices.fingerprint,
        )
        self.reboot = async_to_raw_response_wrapper(
            devices.reboot,
        )
        self.reset = async_to_raw_response_wrapper(
            devices.reset,
        )
        self.resume = async_to_raw_response_wrapper(
            devices.resume,
        )
        self.retrieve_capabilities = async_to_raw_response_wrapper(
            devices.retrieve_capabilities,
        )
        self.set_name = async_to_raw_response_wrapper(
            devices.set_name,
        )
        self.state_history = async_to_raw_response_wrapper(
            devices.state_history,
        )
        self.stop = async_to_raw_response_wrapper(
            devices.stop,
        )
        self.summary = async_to_raw_response_wrapper(
            devices.summary,
        )
        self.terminate = async_to_raw_response_wrapper(
            devices.terminate,
        )
        self.update_idle_timeout = async_to_raw_response_wrapper(
            devices.update_idle_timeout,
        )
        self.wait_ready = async_to_raw_response_wrapper(
            devices.wait_ready,
        )

    @cached_property
    def idle_timeout(self) -> AsyncIdleTimeoutResourceWithRawResponse:
        return AsyncIdleTimeoutResourceWithRawResponse(self._devices.idle_timeout)

    @cached_property
    def actions(self) -> AsyncActionsResourceWithRawResponse:
        return AsyncActionsResourceWithRawResponse(self._devices.actions)

    @cached_property
    def apps(self) -> AsyncAppsResourceWithRawResponse:
        return AsyncAppsResourceWithRawResponse(self._devices.apps)

    @cached_property
    def esim(self) -> AsyncEsimResourceWithRawResponse:
        return AsyncEsimResourceWithRawResponse(self._devices.esim)

    @cached_property
    def files(self) -> AsyncFilesResourceWithRawResponse:
        return AsyncFilesResourceWithRawResponse(self._devices.files)

    @cached_property
    def keyboard(self) -> AsyncKeyboardResourceWithRawResponse:
        return AsyncKeyboardResourceWithRawResponse(self._devices.keyboard)

    @cached_property
    def location(self) -> AsyncLocationResourceWithRawResponse:
        return AsyncLocationResourceWithRawResponse(self._devices.location)

    @cached_property
    def packages(self) -> AsyncPackagesResourceWithRawResponse:
        return AsyncPackagesResourceWithRawResponse(self._devices.packages)

    @cached_property
    def profile(self) -> AsyncProfileResourceWithRawResponse:
        return AsyncProfileResourceWithRawResponse(self._devices.profile)

    @cached_property
    def proxy(self) -> AsyncProxyResourceWithRawResponse:
        return AsyncProxyResourceWithRawResponse(self._devices.proxy)

    @cached_property
    def screenshots(self) -> AsyncScreenshotsResourceWithRawResponse:
        return AsyncScreenshotsResourceWithRawResponse(self._devices.screenshots)

    @cached_property
    def state(self) -> AsyncStateResourceWithRawResponse:
        return AsyncStateResourceWithRawResponse(self._devices.state)

    @cached_property
    def tasks(self) -> AsyncTasksResourceWithRawResponse:
        return AsyncTasksResourceWithRawResponse(self._devices.tasks)

    @cached_property
    def clipboard(self) -> AsyncClipboardResourceWithRawResponse:
        return AsyncClipboardResourceWithRawResponse(self._devices.clipboard)

    @cached_property
    def timezone(self) -> AsyncTimezoneResourceWithRawResponse:
        return AsyncTimezoneResourceWithRawResponse(self._devices.timezone)

    @cached_property
    def language(self) -> AsyncLanguageResourceWithRawResponse:
        return AsyncLanguageResourceWithRawResponse(self._devices.language)

    @cached_property
    def deep_link(self) -> AsyncDeepLinkResourceWithRawResponse:
        return AsyncDeepLinkResourceWithRawResponse(self._devices.deep_link)

    @cached_property
    def browser(self) -> AsyncBrowserResourceWithRawResponse:
        return AsyncBrowserResourceWithRawResponse(self._devices.browser)

    @cached_property
    def kiosk(self) -> AsyncKioskResourceWithRawResponse:
        return AsyncKioskResourceWithRawResponse(self._devices.kiosk)

    @cached_property
    def recordings(self) -> AsyncRecordingsResourceWithRawResponse:
        return AsyncRecordingsResourceWithRawResponse(self._devices.recordings)

    @cached_property
    def traffic_sessions(self) -> AsyncTrafficSessionsResourceWithRawResponse:
        return AsyncTrafficSessionsResourceWithRawResponse(self._devices.traffic_sessions)

    @cached_property
    def number(self) -> AsyncNumberResourceWithRawResponse:
        return AsyncNumberResourceWithRawResponse(self._devices.number)

    @cached_property
    def number_bindings(self) -> AsyncNumberBindingsResourceWithRawResponse:
        return AsyncNumberBindingsResourceWithRawResponse(self._devices.number_bindings)


class DevicesResourceWithStreamingResponse:
    def __init__(self, devices: DevicesResource) -> None:
        self._devices = devices

        self.create = to_streamed_response_wrapper(
            devices.create,
        )
        self.retrieve = to_streamed_response_wrapper(
            devices.retrieve,
        )
        self.list = to_streamed_response_wrapper(
            devices.list,
        )
        self.count = (  # pyright: ignore[reportDeprecated]
            to_streamed_response_wrapper(
                devices.count,  # pyright: ignore[reportDeprecated],
            )
        )
        self.fingerprint = to_streamed_response_wrapper(
            devices.fingerprint,
        )
        self.reboot = to_streamed_response_wrapper(
            devices.reboot,
        )
        self.reset = to_streamed_response_wrapper(
            devices.reset,
        )
        self.resume = to_streamed_response_wrapper(
            devices.resume,
        )
        self.retrieve_capabilities = to_streamed_response_wrapper(
            devices.retrieve_capabilities,
        )
        self.set_name = to_streamed_response_wrapper(
            devices.set_name,
        )
        self.state_history = to_streamed_response_wrapper(
            devices.state_history,
        )
        self.stop = to_streamed_response_wrapper(
            devices.stop,
        )
        self.summary = to_streamed_response_wrapper(
            devices.summary,
        )
        self.terminate = to_streamed_response_wrapper(
            devices.terminate,
        )
        self.update_idle_timeout = to_streamed_response_wrapper(
            devices.update_idle_timeout,
        )
        self.wait_ready = to_streamed_response_wrapper(
            devices.wait_ready,
        )

    @cached_property
    def idle_timeout(self) -> IdleTimeoutResourceWithStreamingResponse:
        return IdleTimeoutResourceWithStreamingResponse(self._devices.idle_timeout)

    @cached_property
    def actions(self) -> ActionsResourceWithStreamingResponse:
        return ActionsResourceWithStreamingResponse(self._devices.actions)

    @cached_property
    def apps(self) -> AppsResourceWithStreamingResponse:
        return AppsResourceWithStreamingResponse(self._devices.apps)

    @cached_property
    def esim(self) -> EsimResourceWithStreamingResponse:
        return EsimResourceWithStreamingResponse(self._devices.esim)

    @cached_property
    def files(self) -> FilesResourceWithStreamingResponse:
        return FilesResourceWithStreamingResponse(self._devices.files)

    @cached_property
    def keyboard(self) -> KeyboardResourceWithStreamingResponse:
        return KeyboardResourceWithStreamingResponse(self._devices.keyboard)

    @cached_property
    def location(self) -> LocationResourceWithStreamingResponse:
        return LocationResourceWithStreamingResponse(self._devices.location)

    @cached_property
    def packages(self) -> PackagesResourceWithStreamingResponse:
        return PackagesResourceWithStreamingResponse(self._devices.packages)

    @cached_property
    def profile(self) -> ProfileResourceWithStreamingResponse:
        return ProfileResourceWithStreamingResponse(self._devices.profile)

    @cached_property
    def proxy(self) -> ProxyResourceWithStreamingResponse:
        return ProxyResourceWithStreamingResponse(self._devices.proxy)

    @cached_property
    def screenshots(self) -> ScreenshotsResourceWithStreamingResponse:
        return ScreenshotsResourceWithStreamingResponse(self._devices.screenshots)

    @cached_property
    def state(self) -> StateResourceWithStreamingResponse:
        return StateResourceWithStreamingResponse(self._devices.state)

    @cached_property
    def tasks(self) -> TasksResourceWithStreamingResponse:
        return TasksResourceWithStreamingResponse(self._devices.tasks)

    @cached_property
    def clipboard(self) -> ClipboardResourceWithStreamingResponse:
        return ClipboardResourceWithStreamingResponse(self._devices.clipboard)

    @cached_property
    def timezone(self) -> TimezoneResourceWithStreamingResponse:
        return TimezoneResourceWithStreamingResponse(self._devices.timezone)

    @cached_property
    def language(self) -> LanguageResourceWithStreamingResponse:
        return LanguageResourceWithStreamingResponse(self._devices.language)

    @cached_property
    def deep_link(self) -> DeepLinkResourceWithStreamingResponse:
        return DeepLinkResourceWithStreamingResponse(self._devices.deep_link)

    @cached_property
    def browser(self) -> BrowserResourceWithStreamingResponse:
        return BrowserResourceWithStreamingResponse(self._devices.browser)

    @cached_property
    def kiosk(self) -> KioskResourceWithStreamingResponse:
        return KioskResourceWithStreamingResponse(self._devices.kiosk)

    @cached_property
    def recordings(self) -> RecordingsResourceWithStreamingResponse:
        return RecordingsResourceWithStreamingResponse(self._devices.recordings)

    @cached_property
    def traffic_sessions(self) -> TrafficSessionsResourceWithStreamingResponse:
        return TrafficSessionsResourceWithStreamingResponse(self._devices.traffic_sessions)

    @cached_property
    def number(self) -> NumberResourceWithStreamingResponse:
        return NumberResourceWithStreamingResponse(self._devices.number)

    @cached_property
    def number_bindings(self) -> NumberBindingsResourceWithStreamingResponse:
        return NumberBindingsResourceWithStreamingResponse(self._devices.number_bindings)


class AsyncDevicesResourceWithStreamingResponse:
    def __init__(self, devices: AsyncDevicesResource) -> None:
        self._devices = devices

        self.create = async_to_streamed_response_wrapper(
            devices.create,
        )
        self.retrieve = async_to_streamed_response_wrapper(
            devices.retrieve,
        )
        self.list = async_to_streamed_response_wrapper(
            devices.list,
        )
        self.count = (  # pyright: ignore[reportDeprecated]
            async_to_streamed_response_wrapper(
                devices.count,  # pyright: ignore[reportDeprecated],
            )
        )
        self.fingerprint = async_to_streamed_response_wrapper(
            devices.fingerprint,
        )
        self.reboot = async_to_streamed_response_wrapper(
            devices.reboot,
        )
        self.reset = async_to_streamed_response_wrapper(
            devices.reset,
        )
        self.resume = async_to_streamed_response_wrapper(
            devices.resume,
        )
        self.retrieve_capabilities = async_to_streamed_response_wrapper(
            devices.retrieve_capabilities,
        )
        self.set_name = async_to_streamed_response_wrapper(
            devices.set_name,
        )
        self.state_history = async_to_streamed_response_wrapper(
            devices.state_history,
        )
        self.stop = async_to_streamed_response_wrapper(
            devices.stop,
        )
        self.summary = async_to_streamed_response_wrapper(
            devices.summary,
        )
        self.terminate = async_to_streamed_response_wrapper(
            devices.terminate,
        )
        self.update_idle_timeout = async_to_streamed_response_wrapper(
            devices.update_idle_timeout,
        )
        self.wait_ready = async_to_streamed_response_wrapper(
            devices.wait_ready,
        )

    @cached_property
    def idle_timeout(self) -> AsyncIdleTimeoutResourceWithStreamingResponse:
        return AsyncIdleTimeoutResourceWithStreamingResponse(self._devices.idle_timeout)

    @cached_property
    def actions(self) -> AsyncActionsResourceWithStreamingResponse:
        return AsyncActionsResourceWithStreamingResponse(self._devices.actions)

    @cached_property
    def apps(self) -> AsyncAppsResourceWithStreamingResponse:
        return AsyncAppsResourceWithStreamingResponse(self._devices.apps)

    @cached_property
    def esim(self) -> AsyncEsimResourceWithStreamingResponse:
        return AsyncEsimResourceWithStreamingResponse(self._devices.esim)

    @cached_property
    def files(self) -> AsyncFilesResourceWithStreamingResponse:
        return AsyncFilesResourceWithStreamingResponse(self._devices.files)

    @cached_property
    def keyboard(self) -> AsyncKeyboardResourceWithStreamingResponse:
        return AsyncKeyboardResourceWithStreamingResponse(self._devices.keyboard)

    @cached_property
    def location(self) -> AsyncLocationResourceWithStreamingResponse:
        return AsyncLocationResourceWithStreamingResponse(self._devices.location)

    @cached_property
    def packages(self) -> AsyncPackagesResourceWithStreamingResponse:
        return AsyncPackagesResourceWithStreamingResponse(self._devices.packages)

    @cached_property
    def profile(self) -> AsyncProfileResourceWithStreamingResponse:
        return AsyncProfileResourceWithStreamingResponse(self._devices.profile)

    @cached_property
    def proxy(self) -> AsyncProxyResourceWithStreamingResponse:
        return AsyncProxyResourceWithStreamingResponse(self._devices.proxy)

    @cached_property
    def screenshots(self) -> AsyncScreenshotsResourceWithStreamingResponse:
        return AsyncScreenshotsResourceWithStreamingResponse(self._devices.screenshots)

    @cached_property
    def state(self) -> AsyncStateResourceWithStreamingResponse:
        return AsyncStateResourceWithStreamingResponse(self._devices.state)

    @cached_property
    def tasks(self) -> AsyncTasksResourceWithStreamingResponse:
        return AsyncTasksResourceWithStreamingResponse(self._devices.tasks)

    @cached_property
    def clipboard(self) -> AsyncClipboardResourceWithStreamingResponse:
        return AsyncClipboardResourceWithStreamingResponse(self._devices.clipboard)

    @cached_property
    def timezone(self) -> AsyncTimezoneResourceWithStreamingResponse:
        return AsyncTimezoneResourceWithStreamingResponse(self._devices.timezone)

    @cached_property
    def language(self) -> AsyncLanguageResourceWithStreamingResponse:
        return AsyncLanguageResourceWithStreamingResponse(self._devices.language)

    @cached_property
    def deep_link(self) -> AsyncDeepLinkResourceWithStreamingResponse:
        return AsyncDeepLinkResourceWithStreamingResponse(self._devices.deep_link)

    @cached_property
    def browser(self) -> AsyncBrowserResourceWithStreamingResponse:
        return AsyncBrowserResourceWithStreamingResponse(self._devices.browser)

    @cached_property
    def kiosk(self) -> AsyncKioskResourceWithStreamingResponse:
        return AsyncKioskResourceWithStreamingResponse(self._devices.kiosk)

    @cached_property
    def recordings(self) -> AsyncRecordingsResourceWithStreamingResponse:
        return AsyncRecordingsResourceWithStreamingResponse(self._devices.recordings)

    @cached_property
    def traffic_sessions(self) -> AsyncTrafficSessionsResourceWithStreamingResponse:
        return AsyncTrafficSessionsResourceWithStreamingResponse(self._devices.traffic_sessions)

    @cached_property
    def number(self) -> AsyncNumberResourceWithStreamingResponse:
        return AsyncNumberResourceWithStreamingResponse(self._devices.number)

    @cached_property
    def number_bindings(self) -> AsyncNumberBindingsResourceWithStreamingResponse:
        return AsyncNumberBindingsResourceWithStreamingResponse(self._devices.number_bindings)
