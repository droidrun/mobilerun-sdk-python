# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal

import httpx

from ...types import credential_list_params, credential_retrieve_field_params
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
from .packages.packages import (
    PackagesResource,
    AsyncPackagesResource,
    PackagesResourceWithRawResponse,
    AsyncPackagesResourceWithRawResponse,
    PackagesResourceWithStreamingResponse,
    AsyncPackagesResourceWithStreamingResponse,
)
from .onepassword.onepassword import (
    OnepasswordResource,
    AsyncOnepasswordResource,
    OnepasswordResourceWithRawResponse,
    AsyncOnepasswordResourceWithRawResponse,
    OnepasswordResourceWithStreamingResponse,
    AsyncOnepasswordResourceWithStreamingResponse,
)
from ...types.credential_list_response import CredentialListResponse
from ...types.credential_retrieve_response import CredentialRetrieveResponse
from ...types.credential_retrieve_field_response import CredentialRetrieveFieldResponse

__all__ = ["CredentialsResource", "AsyncCredentialsResource"]


class CredentialsResource(SyncAPIResource):
    @cached_property
    def packages(self) -> PackagesResource:
        return PackagesResource(self._client)

    @cached_property
    def onepassword(self) -> OnepasswordResource:
        return OnepasswordResource(self._client)

    @cached_property
    def with_raw_response(self) -> CredentialsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/droidrun/mobilerun-sdk-python#accessing-raw-response-data-eg-headers
        """
        return CredentialsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> CredentialsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/droidrun/mobilerun-sdk-python#with_streaming_response
        """
        return CredentialsResourceWithStreamingResponse(self)

    def retrieve(
        self,
        credential_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CredentialRetrieveResponse:
        """
        Returns one credential by its id: package, name, label and the field types,
        never values. Unknown ids and ids of another owner answer 404.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not credential_id:
            raise ValueError(f"Expected a non-empty value for `credential_id` but received {credential_id!r}")
        return self._get(
            path_template("/credentials/{credential_id}", credential_id=credential_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=CredentialRetrieveResponse,
        )

    def list(
        self,
        *,
        page: int | Omit = omit,
        page_size: int | Omit = omit,
        values: Literal["true", "false"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CredentialListResponse:
        """
        Returns a paginated list of all credentials belonging to the authenticated user
        across every package. Accepts standard pagination query parameters and responds
        with the credential items plus pagination metadata. Use values=false to list
        native fields without values.

        Args:
          values: Set false to omit field values.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get(
            "/credentials",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "page": page,
                        "page_size": page_size,
                        "values": values,
                    },
                    credential_list_params.CredentialListParams,
                ),
            ),
            cast_to=CredentialListResponse,
        )

    def retrieve_field(
        self,
        field_type: Literal[
            "email",
            "username",
            "password",
            "api_token",
            "phone_number",
            "two_factor_secret",
            "backup_codes",
            "cc_number",
            "cc_exp",
            "cc_csc",
            "cc_name",
        ],
        *,
        credential_id: str,
        app: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CredentialRetrieveFieldResponse:
        """
        Returns the credential by id reduced to the one field of the given `fieldType`,
        with its value. Only credentials with values stored in Mobilerun are served: 404
        when the id is unknown, belongs to another owner, the credential is linked
        (1Password or wallet), or has no such field. `app` (required) is the app package
        in the foreground: the owner compares it, in the stored folder form, with the
        credential's package and answers 409 credential_app_mismatch without a value
        unless it matches or the credential is in all_apps; payment cards are always
        refused with 409. Every call writes an identifiers-only audit log line, and a
        refusal a second one.

        Args:
          app: The app package in the foreground (e.g. com.example.app). The value is only
              returned for a credential stored under this app or in all_apps.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not credential_id:
            raise ValueError(f"Expected a non-empty value for `credential_id` but received {credential_id!r}")
        if not field_type:
            raise ValueError(f"Expected a non-empty value for `field_type` but received {field_type!r}")
        return self._get(
            path_template(
                "/credentials/{credential_id}/fields/{field_type}", credential_id=credential_id, field_type=field_type
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform({"app": app}, credential_retrieve_field_params.CredentialRetrieveFieldParams),
            ),
            cast_to=CredentialRetrieveFieldResponse,
        )


class AsyncCredentialsResource(AsyncAPIResource):
    @cached_property
    def packages(self) -> AsyncPackagesResource:
        return AsyncPackagesResource(self._client)

    @cached_property
    def onepassword(self) -> AsyncOnepasswordResource:
        return AsyncOnepasswordResource(self._client)

    @cached_property
    def with_raw_response(self) -> AsyncCredentialsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/droidrun/mobilerun-sdk-python#accessing-raw-response-data-eg-headers
        """
        return AsyncCredentialsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncCredentialsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/droidrun/mobilerun-sdk-python#with_streaming_response
        """
        return AsyncCredentialsResourceWithStreamingResponse(self)

    async def retrieve(
        self,
        credential_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CredentialRetrieveResponse:
        """
        Returns one credential by its id: package, name, label and the field types,
        never values. Unknown ids and ids of another owner answer 404.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not credential_id:
            raise ValueError(f"Expected a non-empty value for `credential_id` but received {credential_id!r}")
        return await self._get(
            path_template("/credentials/{credential_id}", credential_id=credential_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=CredentialRetrieveResponse,
        )

    async def list(
        self,
        *,
        page: int | Omit = omit,
        page_size: int | Omit = omit,
        values: Literal["true", "false"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CredentialListResponse:
        """
        Returns a paginated list of all credentials belonging to the authenticated user
        across every package. Accepts standard pagination query parameters and responds
        with the credential items plus pagination metadata. Use values=false to list
        native fields without values.

        Args:
          values: Set false to omit field values.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._get(
            "/credentials",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "page": page,
                        "page_size": page_size,
                        "values": values,
                    },
                    credential_list_params.CredentialListParams,
                ),
            ),
            cast_to=CredentialListResponse,
        )

    async def retrieve_field(
        self,
        field_type: Literal[
            "email",
            "username",
            "password",
            "api_token",
            "phone_number",
            "two_factor_secret",
            "backup_codes",
            "cc_number",
            "cc_exp",
            "cc_csc",
            "cc_name",
        ],
        *,
        credential_id: str,
        app: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CredentialRetrieveFieldResponse:
        """
        Returns the credential by id reduced to the one field of the given `fieldType`,
        with its value. Only credentials with values stored in Mobilerun are served: 404
        when the id is unknown, belongs to another owner, the credential is linked
        (1Password or wallet), or has no such field. `app` (required) is the app package
        in the foreground: the owner compares it, in the stored folder form, with the
        credential's package and answers 409 credential_app_mismatch without a value
        unless it matches or the credential is in all_apps; payment cards are always
        refused with 409. Every call writes an identifiers-only audit log line, and a
        refusal a second one.

        Args:
          app: The app package in the foreground (e.g. com.example.app). The value is only
              returned for a credential stored under this app or in all_apps.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not credential_id:
            raise ValueError(f"Expected a non-empty value for `credential_id` but received {credential_id!r}")
        if not field_type:
            raise ValueError(f"Expected a non-empty value for `field_type` but received {field_type!r}")
        return await self._get(
            path_template(
                "/credentials/{credential_id}/fields/{field_type}", credential_id=credential_id, field_type=field_type
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {"app": app}, credential_retrieve_field_params.CredentialRetrieveFieldParams
                ),
            ),
            cast_to=CredentialRetrieveFieldResponse,
        )


class CredentialsResourceWithRawResponse:
    def __init__(self, credentials: CredentialsResource) -> None:
        self._credentials = credentials

        self.retrieve = to_raw_response_wrapper(
            credentials.retrieve,
        )
        self.list = to_raw_response_wrapper(
            credentials.list,
        )
        self.retrieve_field = to_raw_response_wrapper(
            credentials.retrieve_field,
        )

    @cached_property
    def packages(self) -> PackagesResourceWithRawResponse:
        return PackagesResourceWithRawResponse(self._credentials.packages)

    @cached_property
    def onepassword(self) -> OnepasswordResourceWithRawResponse:
        return OnepasswordResourceWithRawResponse(self._credentials.onepassword)


class AsyncCredentialsResourceWithRawResponse:
    def __init__(self, credentials: AsyncCredentialsResource) -> None:
        self._credentials = credentials

        self.retrieve = async_to_raw_response_wrapper(
            credentials.retrieve,
        )
        self.list = async_to_raw_response_wrapper(
            credentials.list,
        )
        self.retrieve_field = async_to_raw_response_wrapper(
            credentials.retrieve_field,
        )

    @cached_property
    def packages(self) -> AsyncPackagesResourceWithRawResponse:
        return AsyncPackagesResourceWithRawResponse(self._credentials.packages)

    @cached_property
    def onepassword(self) -> AsyncOnepasswordResourceWithRawResponse:
        return AsyncOnepasswordResourceWithRawResponse(self._credentials.onepassword)


class CredentialsResourceWithStreamingResponse:
    def __init__(self, credentials: CredentialsResource) -> None:
        self._credentials = credentials

        self.retrieve = to_streamed_response_wrapper(
            credentials.retrieve,
        )
        self.list = to_streamed_response_wrapper(
            credentials.list,
        )
        self.retrieve_field = to_streamed_response_wrapper(
            credentials.retrieve_field,
        )

    @cached_property
    def packages(self) -> PackagesResourceWithStreamingResponse:
        return PackagesResourceWithStreamingResponse(self._credentials.packages)

    @cached_property
    def onepassword(self) -> OnepasswordResourceWithStreamingResponse:
        return OnepasswordResourceWithStreamingResponse(self._credentials.onepassword)


class AsyncCredentialsResourceWithStreamingResponse:
    def __init__(self, credentials: AsyncCredentialsResource) -> None:
        self._credentials = credentials

        self.retrieve = async_to_streamed_response_wrapper(
            credentials.retrieve,
        )
        self.list = async_to_streamed_response_wrapper(
            credentials.list,
        )
        self.retrieve_field = async_to_streamed_response_wrapper(
            credentials.retrieve_field,
        )

    @cached_property
    def packages(self) -> AsyncPackagesResourceWithStreamingResponse:
        return AsyncPackagesResourceWithStreamingResponse(self._credentials.packages)

    @cached_property
    def onepassword(self) -> AsyncOnepasswordResourceWithStreamingResponse:
        return AsyncOnepasswordResourceWithStreamingResponse(self._credentials.onepassword)
