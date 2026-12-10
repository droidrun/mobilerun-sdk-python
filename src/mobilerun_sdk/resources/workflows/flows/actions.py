# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import typing_extensions
from typing import Iterable, Optional

import httpx

from ...._types import Body, Omit, Query, Headers, NotGiven, omit, not_given
from ...._utils import path_template, maybe_transform, async_maybe_transform
from ...._compat import cached_property
from ...._resource import SyncAPIResource, AsyncAPIResource
from ...._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ...._base_client import make_request_options
from ....types.workflows.flows import action_add_params, action_replace_params
from ....types.workflows.flows.action_add_response import ActionAddResponse
from ....types.workflows.flows.action_list_response import ActionListResponse
from ....types.workflows.flows.action_remove_response import ActionRemoveResponse
from ....types.workflows.flows.action_replace_response import ActionReplaceResponse

__all__ = ["ActionsResource", "AsyncActionsResource"]


class ActionsResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> ActionsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/droidrun/mobilerun-sdk-python#accessing-raw-response-data-eg-headers
        """
        return ActionsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> ActionsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/droidrun/mobilerun-sdk-python#with_streaming_response
        """
        return ActionsResourceWithStreamingResponse(self)

    @typing_extensions.deprecated("deprecated")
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
    ) -> ActionListResponse:
        """
        Return the ordered list of actions attached to a flow, including any nested
        child actions. Returns 404 if the flow does not exist.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not flow_id:
            raise ValueError(f"Expected a non-empty value for `flow_id` but received {flow_id!r}")
        return self._get(
            path_template("/flows/{flow_id}/actions", flow_id=flow_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ActionListResponse,
        )

    @typing_extensions.deprecated("deprecated")
    def add(
        self,
        flow_id: str,
        *,
        action_id: str,
        position: int,
        children: Iterable[action_add_params.Child] | Omit = omit,
        continue_on_error: bool | Omit = omit,
        key: str | Omit = omit,
        name_override: str | Omit = omit,
        overrides: Optional[action_add_params.Overrides] | Omit = omit,
        parent_flow_action_id: Optional[str] | Omit = omit,
        recording_enabled: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> ActionAddResponse:
        """
        Append a single action to a flow at the given `position`, optionally nesting it
        under a `parentFlowActionId` or supplying its own `children`. Supports a
        `nameOverride`, param `overrides`, and `continueOnError`. Returns 404 if the
        flow does not exist.

        Supports an optional `Idempotency-Key` header (1-255 printable ASCII
        characters). Replays with the same key and an identical body return the original
        201; a changed body under the same key returns 422 `idempotency_key_reused`.

        Args:
          key: Stable identifier used by template resolution v2+ to address this step as
              {{key.field}}. Omitted keys are derived from the step name whenever a flow is
              created. For template resolution v3, replacing an existing flow's full action
              tree requires every step to carry an explicit key — a missing key is rejected
              there, not derived, so a name change can never silently move a step's key.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not flow_id:
            raise ValueError(f"Expected a non-empty value for `flow_id` but received {flow_id!r}")
        return self._post(
            path_template("/flows/{flow_id}/actions", flow_id=flow_id),
            body=maybe_transform(
                {
                    "action_id": action_id,
                    "position": position,
                    "children": children,
                    "continue_on_error": continue_on_error,
                    "key": key,
                    "name_override": name_override,
                    "overrides": overrides,
                    "parent_flow_action_id": parent_flow_action_id,
                    "recording_enabled": recording_enabled,
                },
                action_add_params.ActionAddParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=ActionAddResponse,
        )

    @typing_extensions.deprecated("deprecated")
    def remove(
        self,
        flow_action_id: str,
        *,
        flow_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> ActionRemoveResponse:
        """Remove a single action from a flow by its `flowActionId`.

        Returns 404 if the
        flow or flow action does not exist.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not flow_id:
            raise ValueError(f"Expected a non-empty value for `flow_id` but received {flow_id!r}")
        if not flow_action_id:
            raise ValueError(f"Expected a non-empty value for `flow_action_id` but received {flow_action_id!r}")
        return self._delete(
            path_template("/flows/{flow_id}/actions/{flow_action_id}", flow_id=flow_id, flow_action_id=flow_action_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=ActionRemoveResponse,
        )

    @typing_extensions.deprecated("deprecated")
    def replace(
        self,
        flow_id: str,
        *,
        actions: Iterable[action_replace_params.Action],
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> ActionReplaceResponse:
        """
        Replace a flow's entire action list with the supplied set (at least one
        required). Each action references an `actionId` and a unique `position`, and may
        include nested `children`, a `nameOverride`, param `overrides`, and a
        `continueOnError` flag. Returns 404 if the flow does not exist.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not flow_id:
            raise ValueError(f"Expected a non-empty value for `flow_id` but received {flow_id!r}")
        return self._put(
            path_template("/flows/{flow_id}/actions", flow_id=flow_id),
            body=maybe_transform({"actions": actions}, action_replace_params.ActionReplaceParams),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=ActionReplaceResponse,
        )


class AsyncActionsResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncActionsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/droidrun/mobilerun-sdk-python#accessing-raw-response-data-eg-headers
        """
        return AsyncActionsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncActionsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/droidrun/mobilerun-sdk-python#with_streaming_response
        """
        return AsyncActionsResourceWithStreamingResponse(self)

    @typing_extensions.deprecated("deprecated")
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
    ) -> ActionListResponse:
        """
        Return the ordered list of actions attached to a flow, including any nested
        child actions. Returns 404 if the flow does not exist.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not flow_id:
            raise ValueError(f"Expected a non-empty value for `flow_id` but received {flow_id!r}")
        return await self._get(
            path_template("/flows/{flow_id}/actions", flow_id=flow_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ActionListResponse,
        )

    @typing_extensions.deprecated("deprecated")
    async def add(
        self,
        flow_id: str,
        *,
        action_id: str,
        position: int,
        children: Iterable[action_add_params.Child] | Omit = omit,
        continue_on_error: bool | Omit = omit,
        key: str | Omit = omit,
        name_override: str | Omit = omit,
        overrides: Optional[action_add_params.Overrides] | Omit = omit,
        parent_flow_action_id: Optional[str] | Omit = omit,
        recording_enabled: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> ActionAddResponse:
        """
        Append a single action to a flow at the given `position`, optionally nesting it
        under a `parentFlowActionId` or supplying its own `children`. Supports a
        `nameOverride`, param `overrides`, and `continueOnError`. Returns 404 if the
        flow does not exist.

        Supports an optional `Idempotency-Key` header (1-255 printable ASCII
        characters). Replays with the same key and an identical body return the original
        201; a changed body under the same key returns 422 `idempotency_key_reused`.

        Args:
          key: Stable identifier used by template resolution v2+ to address this step as
              {{key.field}}. Omitted keys are derived from the step name whenever a flow is
              created. For template resolution v3, replacing an existing flow's full action
              tree requires every step to carry an explicit key — a missing key is rejected
              there, not derived, so a name change can never silently move a step's key.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not flow_id:
            raise ValueError(f"Expected a non-empty value for `flow_id` but received {flow_id!r}")
        return await self._post(
            path_template("/flows/{flow_id}/actions", flow_id=flow_id),
            body=await async_maybe_transform(
                {
                    "action_id": action_id,
                    "position": position,
                    "children": children,
                    "continue_on_error": continue_on_error,
                    "key": key,
                    "name_override": name_override,
                    "overrides": overrides,
                    "parent_flow_action_id": parent_flow_action_id,
                    "recording_enabled": recording_enabled,
                },
                action_add_params.ActionAddParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=ActionAddResponse,
        )

    @typing_extensions.deprecated("deprecated")
    async def remove(
        self,
        flow_action_id: str,
        *,
        flow_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> ActionRemoveResponse:
        """Remove a single action from a flow by its `flowActionId`.

        Returns 404 if the
        flow or flow action does not exist.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not flow_id:
            raise ValueError(f"Expected a non-empty value for `flow_id` but received {flow_id!r}")
        if not flow_action_id:
            raise ValueError(f"Expected a non-empty value for `flow_action_id` but received {flow_action_id!r}")
        return await self._delete(
            path_template("/flows/{flow_id}/actions/{flow_action_id}", flow_id=flow_id, flow_action_id=flow_action_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=ActionRemoveResponse,
        )

    @typing_extensions.deprecated("deprecated")
    async def replace(
        self,
        flow_id: str,
        *,
        actions: Iterable[action_replace_params.Action],
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> ActionReplaceResponse:
        """
        Replace a flow's entire action list with the supplied set (at least one
        required). Each action references an `actionId` and a unique `position`, and may
        include nested `children`, a `nameOverride`, param `overrides`, and a
        `continueOnError` flag. Returns 404 if the flow does not exist.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not flow_id:
            raise ValueError(f"Expected a non-empty value for `flow_id` but received {flow_id!r}")
        return await self._put(
            path_template("/flows/{flow_id}/actions", flow_id=flow_id),
            body=await async_maybe_transform({"actions": actions}, action_replace_params.ActionReplaceParams),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=ActionReplaceResponse,
        )


class ActionsResourceWithRawResponse:
    def __init__(self, actions: ActionsResource) -> None:
        self._actions = actions

        self.list = (  # pyright: ignore[reportDeprecated]
            to_raw_response_wrapper(
                actions.list,  # pyright: ignore[reportDeprecated],
            )
        )
        self.add = (  # pyright: ignore[reportDeprecated]
            to_raw_response_wrapper(
                actions.add,  # pyright: ignore[reportDeprecated],
            )
        )
        self.remove = (  # pyright: ignore[reportDeprecated]
            to_raw_response_wrapper(
                actions.remove,  # pyright: ignore[reportDeprecated],
            )
        )
        self.replace = (  # pyright: ignore[reportDeprecated]
            to_raw_response_wrapper(
                actions.replace,  # pyright: ignore[reportDeprecated],
            )
        )


class AsyncActionsResourceWithRawResponse:
    def __init__(self, actions: AsyncActionsResource) -> None:
        self._actions = actions

        self.list = (  # pyright: ignore[reportDeprecated]
            async_to_raw_response_wrapper(
                actions.list,  # pyright: ignore[reportDeprecated],
            )
        )
        self.add = (  # pyright: ignore[reportDeprecated]
            async_to_raw_response_wrapper(
                actions.add,  # pyright: ignore[reportDeprecated],
            )
        )
        self.remove = (  # pyright: ignore[reportDeprecated]
            async_to_raw_response_wrapper(
                actions.remove,  # pyright: ignore[reportDeprecated],
            )
        )
        self.replace = (  # pyright: ignore[reportDeprecated]
            async_to_raw_response_wrapper(
                actions.replace,  # pyright: ignore[reportDeprecated],
            )
        )


class ActionsResourceWithStreamingResponse:
    def __init__(self, actions: ActionsResource) -> None:
        self._actions = actions

        self.list = (  # pyright: ignore[reportDeprecated]
            to_streamed_response_wrapper(
                actions.list,  # pyright: ignore[reportDeprecated],
            )
        )
        self.add = (  # pyright: ignore[reportDeprecated]
            to_streamed_response_wrapper(
                actions.add,  # pyright: ignore[reportDeprecated],
            )
        )
        self.remove = (  # pyright: ignore[reportDeprecated]
            to_streamed_response_wrapper(
                actions.remove,  # pyright: ignore[reportDeprecated],
            )
        )
        self.replace = (  # pyright: ignore[reportDeprecated]
            to_streamed_response_wrapper(
                actions.replace,  # pyright: ignore[reportDeprecated],
            )
        )


class AsyncActionsResourceWithStreamingResponse:
    def __init__(self, actions: AsyncActionsResource) -> None:
        self._actions = actions

        self.list = (  # pyright: ignore[reportDeprecated]
            async_to_streamed_response_wrapper(
                actions.list,  # pyright: ignore[reportDeprecated],
            )
        )
        self.add = (  # pyright: ignore[reportDeprecated]
            async_to_streamed_response_wrapper(
                actions.add,  # pyright: ignore[reportDeprecated],
            )
        )
        self.remove = (  # pyright: ignore[reportDeprecated]
            async_to_streamed_response_wrapper(
                actions.remove,  # pyright: ignore[reportDeprecated],
            )
        )
        self.replace = (  # pyright: ignore[reportDeprecated]
            async_to_streamed_response_wrapper(
                actions.replace,  # pyright: ignore[reportDeprecated],
            )
        )
