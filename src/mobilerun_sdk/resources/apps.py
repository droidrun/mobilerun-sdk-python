# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Iterable
from typing_extensions import Literal

import httpx

from ..types import app_list_params, app_create_signed_upload_url_params
from .._types import Body, Omit, Query, Headers, NotGiven, omit, not_given
from .._utils import path_template, maybe_transform, async_maybe_transform
from .._compat import cached_property
from .._resource import SyncAPIResource, AsyncAPIResource
from .._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from .._base_client import make_request_options
from ..types.app_list_response import AppListResponse
from ..types.app_delete_response import AppDeleteResponse
from ..types.app_retrieve_response import AppRetrieveResponse
from ..types.app_mark_failed_response import AppMarkFailedResponse
from ..types.app_list_versions_response import AppListVersionsResponse
from ..types.app_storage_usage_response import AppStorageUsageResponse
from ..types.app_confirm_upload_response import AppConfirmUploadResponse
from ..types.app_create_signed_upload_url_response import AppCreateSignedUploadURLResponse

__all__ = ["AppsResource", "AsyncAppsResource"]


class AppsResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AppsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/droidrun/mobilerun-sdk-python#accessing-raw-response-data-eg-headers
        """
        return AppsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AppsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/droidrun/mobilerun-sdk-python#with_streaming_response
        """
        return AppsResourceWithStreamingResponse(self)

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
    ) -> AppRetrieveResponse:
        """
        Retrieves an app by its ID

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return self._get(
            path_template("/apps/{id}", id=id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=AppRetrieveResponse,
        )

    def list(
        self,
        *,
        order: Literal["asc", "desc"] | Omit = omit,
        page: int | Omit = omit,
        page_size: int | Omit = omit,
        platform: Literal["all", "android", "ios"] | Omit = omit,
        query: str | Omit = omit,
        sort_by: Literal["createdAt", "name"] | Omit = omit,
        source: Literal["user", "system", "portal", "store"] | Omit = omit,
        status: Literal["all", "queued", "available", "failed", "pruned"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AppListResponse:
        """
        Retrieves a paginated list of apps with filtering and search capabilities

        Args:
          source: Only list apps that have a version of this source (for example `user` for the
              apps you uploaded).

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get(
            "/apps",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "order": order,
                        "page": page,
                        "page_size": page_size,
                        "platform": platform,
                        "query": query,
                        "sort_by": sort_by,
                        "source": source,
                        "status": status,
                    },
                    app_list_params.AppListParams,
                ),
            ),
            cast_to=AppListResponse,
        )

    def delete(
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
    ) -> AppDeleteResponse:
        """Deletes your uploads for this app.

        Keeps available Store versions in your
        library. If you have no uploads, nothing changes.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return self._delete(
            path_template("/apps/{id}", id=id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=AppDeleteResponse,
        )

    def confirm_upload(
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
    ) -> AppConfirmUploadResponse:
        """Verifies uploads before making the version available.

        For Android APKs, upload a
        standalone APK or a complete set. Missing splits return 400
        upload_missing_splits. Malformed or mismatched APKs return 400
        upload_invalid_apk. Replaying a successful confirmation skips verification.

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
            path_template("/apps/{id}/confirm-upload", id=id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=AppConfirmUploadResponse,
        )

    def create_signed_upload_url(
        self,
        *,
        bundle_id: str,
        display_name: str,
        files: Iterable[app_create_signed_upload_url_params.File],
        version_code: float,
        version_name: str,
        country: str | Omit = omit,
        description: str | Omit = omit,
        developer_name: str | Omit = omit,
        icon_url: str | Omit = omit,
        platform: Literal["android", "ios"] | Omit = omit,
        target_sdk: float | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> AppCreateSignedUploadURLResponse:
        """
        Creates or updates an app and returns pre-signed upload URLs for each file.
        Honours an optional `Idempotency-Key` header: a retry with the same key and body
        returns the same app and version with freshly signed URLs and
        `Idempotent-Replayed: true`, and never creates a second version. An
        Idempotency-Key is honoured for 7 days; after that it behaves like a fresh
        request. A replay whose version was deleted is a 404; a replay whose version
        already left the queued state is a 409 `idempotency_key_consumed`; a request for
        a version code that is already available is a 409 and leaves that version
        unchanged; a replay that cannot get the version lock within 5 s is a 409
        `idempotency_request_in_progress`. Every response produced by a replay,
        including those 404/409 errors, carries `Idempotent-Replayed: true`. A same-key
        request still in flight after a 5 s wait is a 409
        `idempotency_request_in_progress` (retry after `Retry-After`). With Files
        enabled, SHA and sizeBytes on every member select strict canonical uploads.
        Otherwise returns r2UploadUrls for plain Files PUTs. Confirmation measures size
        without digest verification. Files identities persist across target failures so
        the same key can resume the same members.

        Args:
          country: Country code for Search Results

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        return self._post(
            "/apps/create-signed-upload-url",
            body=maybe_transform(
                {
                    "bundle_id": bundle_id,
                    "display_name": display_name,
                    "files": files,
                    "version_code": version_code,
                    "version_name": version_name,
                    "country": country,
                    "description": description,
                    "developer_name": developer_name,
                    "icon_url": icon_url,
                    "platform": platform,
                    "target_sdk": target_sdk,
                },
                app_create_signed_upload_url_params.AppCreateSignedUploadURLParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=AppCreateSignedUploadURLResponse,
        )

    def list_versions(
        self,
        id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AppListVersionsResponse:
        """
        Retrieves all versions of an app visible to the user (own uploads + system
        versions)

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return self._get(
            path_template("/apps/{id}/versions", id=id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=AppListVersionsResponse,
        )

    def mark_failed(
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
    ) -> AppMarkFailedResponse:
        """Sets a queued app version to failed.

        Already-failed versions return success; any
        other status (for example available) is a 409 and stays unchanged.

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
            path_template("/apps/{id}/mark-failed", id=id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=AppMarkFailedResponse,
        )

    def storage_usage(
        self,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AppStorageUsageResponse:
        """
        Returns the user’s storage allowance in bytes: bytes used, bytes included in the
        plan, the hard maximum (included + max purchasable overage; null = unlimited)
        and whether usage above the included amount is billed as overage. With storage
        billing off there is no limit: only usedBytes is set.
        """
        return self._get(
            "/apps/storage-usage",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=AppStorageUsageResponse,
        )


class AsyncAppsResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncAppsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/droidrun/mobilerun-sdk-python#accessing-raw-response-data-eg-headers
        """
        return AsyncAppsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncAppsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/droidrun/mobilerun-sdk-python#with_streaming_response
        """
        return AsyncAppsResourceWithStreamingResponse(self)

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
    ) -> AppRetrieveResponse:
        """
        Retrieves an app by its ID

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return await self._get(
            path_template("/apps/{id}", id=id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=AppRetrieveResponse,
        )

    async def list(
        self,
        *,
        order: Literal["asc", "desc"] | Omit = omit,
        page: int | Omit = omit,
        page_size: int | Omit = omit,
        platform: Literal["all", "android", "ios"] | Omit = omit,
        query: str | Omit = omit,
        sort_by: Literal["createdAt", "name"] | Omit = omit,
        source: Literal["user", "system", "portal", "store"] | Omit = omit,
        status: Literal["all", "queued", "available", "failed", "pruned"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AppListResponse:
        """
        Retrieves a paginated list of apps with filtering and search capabilities

        Args:
          source: Only list apps that have a version of this source (for example `user` for the
              apps you uploaded).

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._get(
            "/apps",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "order": order,
                        "page": page,
                        "page_size": page_size,
                        "platform": platform,
                        "query": query,
                        "sort_by": sort_by,
                        "source": source,
                        "status": status,
                    },
                    app_list_params.AppListParams,
                ),
            ),
            cast_to=AppListResponse,
        )

    async def delete(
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
    ) -> AppDeleteResponse:
        """Deletes your uploads for this app.

        Keeps available Store versions in your
        library. If you have no uploads, nothing changes.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return await self._delete(
            path_template("/apps/{id}", id=id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=AppDeleteResponse,
        )

    async def confirm_upload(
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
    ) -> AppConfirmUploadResponse:
        """Verifies uploads before making the version available.

        For Android APKs, upload a
        standalone APK or a complete set. Missing splits return 400
        upload_missing_splits. Malformed or mismatched APKs return 400
        upload_invalid_apk. Replaying a successful confirmation skips verification.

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
            path_template("/apps/{id}/confirm-upload", id=id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=AppConfirmUploadResponse,
        )

    async def create_signed_upload_url(
        self,
        *,
        bundle_id: str,
        display_name: str,
        files: Iterable[app_create_signed_upload_url_params.File],
        version_code: float,
        version_name: str,
        country: str | Omit = omit,
        description: str | Omit = omit,
        developer_name: str | Omit = omit,
        icon_url: str | Omit = omit,
        platform: Literal["android", "ios"] | Omit = omit,
        target_sdk: float | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> AppCreateSignedUploadURLResponse:
        """
        Creates or updates an app and returns pre-signed upload URLs for each file.
        Honours an optional `Idempotency-Key` header: a retry with the same key and body
        returns the same app and version with freshly signed URLs and
        `Idempotent-Replayed: true`, and never creates a second version. An
        Idempotency-Key is honoured for 7 days; after that it behaves like a fresh
        request. A replay whose version was deleted is a 404; a replay whose version
        already left the queued state is a 409 `idempotency_key_consumed`; a request for
        a version code that is already available is a 409 and leaves that version
        unchanged; a replay that cannot get the version lock within 5 s is a 409
        `idempotency_request_in_progress`. Every response produced by a replay,
        including those 404/409 errors, carries `Idempotent-Replayed: true`. A same-key
        request still in flight after a 5 s wait is a 409
        `idempotency_request_in_progress` (retry after `Retry-After`). With Files
        enabled, SHA and sizeBytes on every member select strict canonical uploads.
        Otherwise returns r2UploadUrls for plain Files PUTs. Confirmation measures size
        without digest verification. Files identities persist across target failures so
        the same key can resume the same members.

        Args:
          country: Country code for Search Results

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        return await self._post(
            "/apps/create-signed-upload-url",
            body=await async_maybe_transform(
                {
                    "bundle_id": bundle_id,
                    "display_name": display_name,
                    "files": files,
                    "version_code": version_code,
                    "version_name": version_name,
                    "country": country,
                    "description": description,
                    "developer_name": developer_name,
                    "icon_url": icon_url,
                    "platform": platform,
                    "target_sdk": target_sdk,
                },
                app_create_signed_upload_url_params.AppCreateSignedUploadURLParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=AppCreateSignedUploadURLResponse,
        )

    async def list_versions(
        self,
        id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AppListVersionsResponse:
        """
        Retrieves all versions of an app visible to the user (own uploads + system
        versions)

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return await self._get(
            path_template("/apps/{id}/versions", id=id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=AppListVersionsResponse,
        )

    async def mark_failed(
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
    ) -> AppMarkFailedResponse:
        """Sets a queued app version to failed.

        Already-failed versions return success; any
        other status (for example available) is a 409 and stays unchanged.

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
            path_template("/apps/{id}/mark-failed", id=id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=AppMarkFailedResponse,
        )

    async def storage_usage(
        self,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AppStorageUsageResponse:
        """
        Returns the user’s storage allowance in bytes: bytes used, bytes included in the
        plan, the hard maximum (included + max purchasable overage; null = unlimited)
        and whether usage above the included amount is billed as overage. With storage
        billing off there is no limit: only usedBytes is set.
        """
        return await self._get(
            "/apps/storage-usage",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=AppStorageUsageResponse,
        )


class AppsResourceWithRawResponse:
    def __init__(self, apps: AppsResource) -> None:
        self._apps = apps

        self.retrieve = to_raw_response_wrapper(
            apps.retrieve,
        )
        self.list = to_raw_response_wrapper(
            apps.list,
        )
        self.delete = to_raw_response_wrapper(
            apps.delete,
        )
        self.confirm_upload = to_raw_response_wrapper(
            apps.confirm_upload,
        )
        self.create_signed_upload_url = to_raw_response_wrapper(
            apps.create_signed_upload_url,
        )
        self.list_versions = to_raw_response_wrapper(
            apps.list_versions,
        )
        self.mark_failed = to_raw_response_wrapper(
            apps.mark_failed,
        )
        self.storage_usage = to_raw_response_wrapper(
            apps.storage_usage,
        )


class AsyncAppsResourceWithRawResponse:
    def __init__(self, apps: AsyncAppsResource) -> None:
        self._apps = apps

        self.retrieve = async_to_raw_response_wrapper(
            apps.retrieve,
        )
        self.list = async_to_raw_response_wrapper(
            apps.list,
        )
        self.delete = async_to_raw_response_wrapper(
            apps.delete,
        )
        self.confirm_upload = async_to_raw_response_wrapper(
            apps.confirm_upload,
        )
        self.create_signed_upload_url = async_to_raw_response_wrapper(
            apps.create_signed_upload_url,
        )
        self.list_versions = async_to_raw_response_wrapper(
            apps.list_versions,
        )
        self.mark_failed = async_to_raw_response_wrapper(
            apps.mark_failed,
        )
        self.storage_usage = async_to_raw_response_wrapper(
            apps.storage_usage,
        )


class AppsResourceWithStreamingResponse:
    def __init__(self, apps: AppsResource) -> None:
        self._apps = apps

        self.retrieve = to_streamed_response_wrapper(
            apps.retrieve,
        )
        self.list = to_streamed_response_wrapper(
            apps.list,
        )
        self.delete = to_streamed_response_wrapper(
            apps.delete,
        )
        self.confirm_upload = to_streamed_response_wrapper(
            apps.confirm_upload,
        )
        self.create_signed_upload_url = to_streamed_response_wrapper(
            apps.create_signed_upload_url,
        )
        self.list_versions = to_streamed_response_wrapper(
            apps.list_versions,
        )
        self.mark_failed = to_streamed_response_wrapper(
            apps.mark_failed,
        )
        self.storage_usage = to_streamed_response_wrapper(
            apps.storage_usage,
        )


class AsyncAppsResourceWithStreamingResponse:
    def __init__(self, apps: AsyncAppsResource) -> None:
        self._apps = apps

        self.retrieve = async_to_streamed_response_wrapper(
            apps.retrieve,
        )
        self.list = async_to_streamed_response_wrapper(
            apps.list,
        )
        self.delete = async_to_streamed_response_wrapper(
            apps.delete,
        )
        self.confirm_upload = async_to_streamed_response_wrapper(
            apps.confirm_upload,
        )
        self.create_signed_upload_url = async_to_streamed_response_wrapper(
            apps.create_signed_upload_url,
        )
        self.list_versions = async_to_streamed_response_wrapper(
            apps.list_versions,
        )
        self.mark_failed = async_to_streamed_response_wrapper(
            apps.mark_failed,
        )
        self.storage_usage = async_to_streamed_response_wrapper(
            apps.storage_usage,
        )
