# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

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
from ...types.routines import (
    document_create_params,
    document_schema_params,
    document_replace_params,
    document_validate_params,
)
from ...types.routines.document_create_response import DocumentCreateResponse
from ...types.routines.document_schema_response import DocumentSchemaResponse
from ...types.routines.document_replace_response import DocumentReplaceResponse
from ...types.routines.document_retrieve_response import DocumentRetrieveResponse
from ...types.routines.document_validate_response import DocumentValidateResponse

__all__ = ["DocumentResource", "AsyncDocumentResource"]


class DocumentResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> DocumentResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/droidrun/mobilerun-sdk-python#accessing-raw-response-data-eg-headers
        """
        return DocumentResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> DocumentResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/droidrun/mobilerun-sdk-python#with_streaming_response
        """
        return DocumentResourceWithStreamingResponse(self)

    def create(
        self,
        *,
        document: object | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> DocumentCreateResponse:
        """Atomically creates the trigger, actions and disabled flow.

        Body: {document}.
        Optional Idempotency-Key fingerprints the canonical document; identical retries
        reload the resource, changed documents return idempotency_key_reused. The owner
        can enable a routine with at least one step directly through PATCH
        /flows/{flowId} using enabled: true or lifecycleStatus: "enabled", without
        verification. For the verified path used by agent deploys, call POST
        /flows/{flowId}/verify then POST /flows/{flowId}/activate; activation requires a
        successful verification of the current graph.

        Args:
          document: Routine document; format at GET /flows/document-schema

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        return self._post(
            "/routines/document",
            body=maybe_transform({"document": document}, document_create_params.DocumentCreateParams),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=DocumentCreateResponse,
        )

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
    ) -> DocumentRetrieveResponse:
        """
        Returns the canonical routine document, including delivery, recording, health,
        cooldown, owner wake and scheduled inputs. Unsupported stored behavior returns
        document_unsupported with JSON Pointer paths.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not flow_id:
            raise ValueError(f"Expected a non-empty value for `flow_id` but received {flow_id!r}")
        return self._get(
            path_template("/routines/{flow_id}/document", flow_id=flow_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=DocumentRetrieveResponse,
        )

    def replace(
        self,
        flow_id: str,
        *,
        document: object | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> DocumentReplaceResponse:
        """Body: {document}.

        Preserves enabled state. Omitted settings preserves all stored
        settings; present settings replaces them, with absent fields defaulted. Agent
        routines require a new version deployed through the agent. Omitted description,
        devices and trigger options clear their values. Shared triggers return
        trigger_shared and agent-managed routines return routine_agent_managed (409);
        shared action definitions are never modified. To enable a disabled routine with
        at least one step, the owner can PATCH /flows/{flowId} with enabled: true or
        lifecycleStatus: "enabled", without verification. For the verified path used by
        agent deploys, call POST /flows/{flowId}/verify then POST
        /flows/{flowId}/activate; activation requires a successful verification of the
        current graph.

        Args:
          document: Routine document; format at GET /flows/document-schema

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not flow_id:
            raise ValueError(f"Expected a non-empty value for `flow_id` but received {flow_id!r}")
        return self._put(
            path_template("/routines/{flow_id}/document", flow_id=flow_id),
            body=maybe_transform({"document": document}, document_replace_params.DocumentReplaceParams),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=DocumentReplaceResponse,
        )

    def schema(
        self,
        *,
        profile: Literal["agent_routine"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> DocumentSchemaResponse:
        """The optional agent_routine profile lists only agent-eligible steps.

        This is
        authoring guidance; backend validation remains authoritative.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get(
            "/routines/document-schema",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform({"profile": profile}, document_schema_params.DocumentSchemaParams),
            ),
            cast_to=DocumentSchemaResponse,
        )

    def validate(
        self,
        *,
        document: object | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> DocumentValidateResponse:
        """Validates graph, settings and scheduled inputs without writing.

        Disconnected
        delivery destinations produce warnings; create and replace enforce the existing
        delivery connection checks.

        Args:
          document: Routine document; format at GET /flows/document-schema

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        return self._post(
            "/routines/document/validate",
            body=maybe_transform({"document": document}, document_validate_params.DocumentValidateParams),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=DocumentValidateResponse,
        )


class AsyncDocumentResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncDocumentResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/droidrun/mobilerun-sdk-python#accessing-raw-response-data-eg-headers
        """
        return AsyncDocumentResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncDocumentResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/droidrun/mobilerun-sdk-python#with_streaming_response
        """
        return AsyncDocumentResourceWithStreamingResponse(self)

    async def create(
        self,
        *,
        document: object | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> DocumentCreateResponse:
        """Atomically creates the trigger, actions and disabled flow.

        Body: {document}.
        Optional Idempotency-Key fingerprints the canonical document; identical retries
        reload the resource, changed documents return idempotency_key_reused. The owner
        can enable a routine with at least one step directly through PATCH
        /flows/{flowId} using enabled: true or lifecycleStatus: "enabled", without
        verification. For the verified path used by agent deploys, call POST
        /flows/{flowId}/verify then POST /flows/{flowId}/activate; activation requires a
        successful verification of the current graph.

        Args:
          document: Routine document; format at GET /flows/document-schema

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        return await self._post(
            "/routines/document",
            body=await async_maybe_transform({"document": document}, document_create_params.DocumentCreateParams),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=DocumentCreateResponse,
        )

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
    ) -> DocumentRetrieveResponse:
        """
        Returns the canonical routine document, including delivery, recording, health,
        cooldown, owner wake and scheduled inputs. Unsupported stored behavior returns
        document_unsupported with JSON Pointer paths.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not flow_id:
            raise ValueError(f"Expected a non-empty value for `flow_id` but received {flow_id!r}")
        return await self._get(
            path_template("/routines/{flow_id}/document", flow_id=flow_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=DocumentRetrieveResponse,
        )

    async def replace(
        self,
        flow_id: str,
        *,
        document: object | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> DocumentReplaceResponse:
        """Body: {document}.

        Preserves enabled state. Omitted settings preserves all stored
        settings; present settings replaces them, with absent fields defaulted. Agent
        routines require a new version deployed through the agent. Omitted description,
        devices and trigger options clear their values. Shared triggers return
        trigger_shared and agent-managed routines return routine_agent_managed (409);
        shared action definitions are never modified. To enable a disabled routine with
        at least one step, the owner can PATCH /flows/{flowId} with enabled: true or
        lifecycleStatus: "enabled", without verification. For the verified path used by
        agent deploys, call POST /flows/{flowId}/verify then POST
        /flows/{flowId}/activate; activation requires a successful verification of the
        current graph.

        Args:
          document: Routine document; format at GET /flows/document-schema

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not flow_id:
            raise ValueError(f"Expected a non-empty value for `flow_id` but received {flow_id!r}")
        return await self._put(
            path_template("/routines/{flow_id}/document", flow_id=flow_id),
            body=await async_maybe_transform({"document": document}, document_replace_params.DocumentReplaceParams),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=DocumentReplaceResponse,
        )

    async def schema(
        self,
        *,
        profile: Literal["agent_routine"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> DocumentSchemaResponse:
        """The optional agent_routine profile lists only agent-eligible steps.

        This is
        authoring guidance; backend validation remains authoritative.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._get(
            "/routines/document-schema",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform({"profile": profile}, document_schema_params.DocumentSchemaParams),
            ),
            cast_to=DocumentSchemaResponse,
        )

    async def validate(
        self,
        *,
        document: object | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> DocumentValidateResponse:
        """Validates graph, settings and scheduled inputs without writing.

        Disconnected
        delivery destinations produce warnings; create and replace enforce the existing
        delivery connection checks.

        Args:
          document: Routine document; format at GET /flows/document-schema

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        return await self._post(
            "/routines/document/validate",
            body=await async_maybe_transform({"document": document}, document_validate_params.DocumentValidateParams),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=DocumentValidateResponse,
        )


class DocumentResourceWithRawResponse:
    def __init__(self, document: DocumentResource) -> None:
        self._document = document

        self.create = to_raw_response_wrapper(
            document.create,
        )
        self.retrieve = to_raw_response_wrapper(
            document.retrieve,
        )
        self.replace = to_raw_response_wrapper(
            document.replace,
        )
        self.schema = to_raw_response_wrapper(
            document.schema,
        )
        self.validate = to_raw_response_wrapper(
            document.validate,
        )


class AsyncDocumentResourceWithRawResponse:
    def __init__(self, document: AsyncDocumentResource) -> None:
        self._document = document

        self.create = async_to_raw_response_wrapper(
            document.create,
        )
        self.retrieve = async_to_raw_response_wrapper(
            document.retrieve,
        )
        self.replace = async_to_raw_response_wrapper(
            document.replace,
        )
        self.schema = async_to_raw_response_wrapper(
            document.schema,
        )
        self.validate = async_to_raw_response_wrapper(
            document.validate,
        )


class DocumentResourceWithStreamingResponse:
    def __init__(self, document: DocumentResource) -> None:
        self._document = document

        self.create = to_streamed_response_wrapper(
            document.create,
        )
        self.retrieve = to_streamed_response_wrapper(
            document.retrieve,
        )
        self.replace = to_streamed_response_wrapper(
            document.replace,
        )
        self.schema = to_streamed_response_wrapper(
            document.schema,
        )
        self.validate = to_streamed_response_wrapper(
            document.validate,
        )


class AsyncDocumentResourceWithStreamingResponse:
    def __init__(self, document: AsyncDocumentResource) -> None:
        self._document = document

        self.create = async_to_streamed_response_wrapper(
            document.create,
        )
        self.retrieve = async_to_streamed_response_wrapper(
            document.retrieve,
        )
        self.replace = async_to_streamed_response_wrapper(
            document.replace,
        )
        self.schema = async_to_streamed_response_wrapper(
            document.schema,
        )
        self.validate = async_to_streamed_response_wrapper(
            document.validate,
        )
