# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import typing_extensions
from typing import Dict, List, Union, Iterable, Optional
from typing_extensions import Literal, overload

import httpx

from .state import (
    StateResource,
    AsyncStateResource,
    StateResourceWithRawResponse,
    AsyncStateResourceWithRawResponse,
    StateResourceWithStreamingResponse,
    AsyncStateResourceWithStreamingResponse,
)
from .actions import (
    ActionsResource,
    AsyncActionsResource,
    ActionsResourceWithRawResponse,
    AsyncActionsResourceWithRawResponse,
    ActionsResourceWithStreamingResponse,
    AsyncActionsResourceWithStreamingResponse,
)
from ...._types import Body, Omit, Query, Headers, NotGiven, SequenceNotStr, omit, not_given
from ...._utils import path_template, required_args, maybe_transform, async_maybe_transform
from ...._compat import cached_property
from ...._resource import SyncAPIResource, AsyncAPIResource
from ...._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from .scheduled_runs import (
    ScheduledRunsResource,
    AsyncScheduledRunsResource,
    ScheduledRunsResourceWithRawResponse,
    AsyncScheduledRunsResourceWithRawResponse,
    ScheduledRunsResourceWithStreamingResponse,
    AsyncScheduledRunsResourceWithStreamingResponse,
)
from ...._base_client import make_request_options
from ....types.workflows import (
    flow_run_params,
    flow_list_params,
    flow_clone_params,
    flow_create_params,
    flow_update_params,
    flow_verify_params,
    flow_dry_run_params,
    flow_activate_params,
    flow_capacity_params,
    flow_validate_params,
    flow_document_schema_params,
    flow_replace_document_params,
    flow_template_context_params,
    flow_validate_document_params,
    flow_create_from_document_params,
)
from ....types.workflows.flow_run_response import FlowRunResponse
from ....types.workflows.flow_list_response import FlowListResponse
from ....types.workflows.flow_clone_response import FlowCloneResponse
from ....types.workflows.flow_create_response import FlowCreateResponse
from ....types.workflows.flow_delete_response import FlowDeleteResponse
from ....types.workflows.flow_update_response import FlowUpdateResponse
from ....types.workflows.flow_verify_response import FlowVerifyResponse
from ....types.workflows.flow_dry_run_response import FlowDryRunResponse
from ....types.workflows.flow_unblock_response import FlowUnblockResponse
from ....types.workflows.flow_activate_response import FlowActivateResponse
from ....types.workflows.flow_capacity_response import FlowCapacityResponse
from ....types.workflows.flow_retrieve_response import FlowRetrieveResponse
from ....types.workflows.flow_validate_response import FlowValidateResponse
from ....types.workflows.flow_list_repairs_response import FlowListRepairsResponse
from ....types.workflows.flow_document_schema_response import FlowDocumentSchemaResponse
from ....types.workflows.flow_retrieve_repair_response import FlowRetrieveRepairResponse
from ....types.workflows.flow_delivery_options_response import FlowDeliveryOptionsResponse
from ....types.workflows.flow_replace_document_response import FlowReplaceDocumentResponse
from ....types.workflows.flow_template_context_response import FlowTemplateContextResponse
from ....types.workflows.flow_retrieve_document_response import FlowRetrieveDocumentResponse
from ....types.workflows.flow_validate_document_response import FlowValidateDocumentResponse
from ....types.workflows.flow_create_from_document_response import FlowCreateFromDocumentResponse

__all__ = ["FlowsResource", "AsyncFlowsResource"]


class FlowsResource(SyncAPIResource):
    @cached_property
    def scheduled_runs(self) -> ScheduledRunsResource:
        return ScheduledRunsResource(self._client)

    @cached_property
    def actions(self) -> ActionsResource:
        return ActionsResource(self._client)

    @cached_property
    def state(self) -> StateResource:
        return StateResource(self._client)

    @cached_property
    def with_raw_response(self) -> FlowsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/droidrun/mobilerun-sdk-python#accessing-raw-response-data-eg-headers
        """
        return FlowsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> FlowsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/droidrun/mobilerun-sdk-python#with_streaming_response
        """
        return FlowsResourceWithStreamingResponse(self)

    @typing_extensions.deprecated("deprecated")
    def create(
        self,
        *,
        name: str,
        actions: Iterable[flow_create_params.Action] | Omit = omit,
        cooldown_scope: Literal["flow", "device"] | Omit = omit,
        cooldown_seconds: Optional[int] | Omit = omit,
        delivery: flow_create_params.Delivery | Omit = omit,
        description: str | Omit = omit,
        device_ids: SequenceNotStr[str] | Omit = omit,
        enabled: bool | Omit = omit,
        health_monitoring_enabled: bool | Omit = omit,
        notify_on_failure: bool | Omit = omit,
        notify_on_success: bool | Omit = omit,
        notify_webhook_id: Optional[str] | Omit = omit,
        owner_wake: Literal["final", "off"] | Omit = omit,
        recording_enabled: bool | Omit = omit,
        recording_policy: flow_create_params.RecordingPolicy | Omit = omit,
        save_sandbox_logs: bool | Omit = omit,
        self_healing_enabled: bool | Omit = omit,
        self_healing_max_attempts: int | Omit = omit,
        trigger: flow_create_params.Trigger | Omit = omit,
        trigger_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> FlowCreateResponse:
        """Create a flow that binds a trigger to an ordered list of actions.

        Send either
        `triggerId` (an existing trigger) or `trigger` (a new trigger created with the
        flow in one transaction; if the create fails no trigger is left behind). The
        list may be empty or omitted: a routine without steps is stored disabled and
        cannot be enabled, run or verified until it has a step. Enabling it returns 400
        with "Add a step before enabling this routine". Optional settings include target
        `deviceIds`, a cooldown (`cooldownSeconds`/`cooldownScope`), and webhook
        notifications on success or failure.

        Supports an optional `Idempotency-Key` header (1-255 printable ASCII
        characters). Replays with the same key and an identical body return the original
        201; a changed body under the same key returns 422 `idempotency_key_reused`.

        Args:
          enabled: Defaults to true when steps exist. A routine without steps is created disabled;
              explicit true is rejected.

          owner_wake: Defaults to final.

          trigger: Trigger created together with the flow in one transaction. Send either
              `triggerId` or `trigger`.

          trigger_id: Existing trigger to bind. Public create takes either `triggerId` or `trigger`.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        return self._post(
            "/flows",
            body=maybe_transform(
                {
                    "name": name,
                    "actions": actions,
                    "cooldown_scope": cooldown_scope,
                    "cooldown_seconds": cooldown_seconds,
                    "delivery": delivery,
                    "description": description,
                    "device_ids": device_ids,
                    "enabled": enabled,
                    "health_monitoring_enabled": health_monitoring_enabled,
                    "notify_on_failure": notify_on_failure,
                    "notify_on_success": notify_on_success,
                    "notify_webhook_id": notify_webhook_id,
                    "owner_wake": owner_wake,
                    "recording_enabled": recording_enabled,
                    "recording_policy": recording_policy,
                    "save_sandbox_logs": save_sandbox_logs,
                    "self_healing_enabled": self_healing_enabled,
                    "self_healing_max_attempts": self_healing_max_attempts,
                    "trigger": trigger,
                    "trigger_id": trigger_id,
                },
                flow_create_params.FlowCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=FlowCreateResponse,
        )

    @typing_extensions.deprecated("deprecated")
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
    ) -> FlowRetrieveResponse:
        """
        Fetch a single flow by its ID, including its trigger binding, configuration, and
        current status. Returns 404 if no flow matches.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not flow_id:
            raise ValueError(f"Expected a non-empty value for `flow_id` but received {flow_id!r}")
        return self._get(
            path_template("/flows/{flow_id}", flow_id=flow_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=FlowRetrieveResponse,
        )

    @typing_extensions.deprecated("deprecated")
    def update(
        self,
        flow_id: str,
        *,
        actions: Iterable[flow_update_params.Action] | Omit = omit,
        cooldown_scope: Literal["flow", "device"] | Omit = omit,
        cooldown_seconds: Optional[int] | Omit = omit,
        delivery: Optional[flow_update_params.Delivery] | Omit = omit,
        description: str | Omit = omit,
        device_ids: SequenceNotStr[str] | Omit = omit,
        enabled: bool | Omit = omit,
        health_monitoring_enabled: bool | Omit = omit,
        lifecycle_status: Literal["enabled", "disabled"] | Omit = omit,
        name: str | Omit = omit,
        notify_on_failure: bool | Omit = omit,
        notify_on_success: bool | Omit = omit,
        notify_webhook_id: Optional[str] | Omit = omit,
        owner_wake: Literal["final", "off"] | Omit = omit,
        recording_enabled: bool | Omit = omit,
        recording_policy: flow_update_params.RecordingPolicy | Omit = omit,
        save_sandbox_logs: bool | Omit = omit,
        self_healing_enabled: bool | Omit = omit,
        self_healing_max_attempts: int | Omit = omit,
        trigger: flow_update_params.Trigger | Omit = omit,
        trigger_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> FlowUpdateResponse:
        """
        Partially update a flow's settings — name, trigger binding, enabled state,
        target devices, cooldown, or notifications; all fields are optional. `trigger`
        (same rules as PATCH /triggers/{triggerId}) and `actions` (same rules as PUT
        /flows/{flowId}/actions) save the whole routine in one request: everything is
        applied in one transaction, so a rejected part leaves the flow, trigger and
        steps unchanged. A trigger shared with another routine is copied for this
        routine before it is edited; the response `triggerId` is then the new trigger.
        `trigger` and `triggerId` are mutually exclusive. The owner can enable a routine
        directly with `enabled: true` or `lifecycleStatus: "enabled"`, without
        verification; at least one step is required. For the verified path used by agent
        deploys, use POST /flows/{flowId}/verify then POST /flows/{flowId}/activate
        instead. Returns 404 if the flow does not exist.

        Args:
          actions: Replaces the whole step list in the same transaction (same rules as PUT
              /flows/{flowId}/actions). Omit to leave the steps untouched.

          lifecycle_status: Set the visible agent lifecycle. Archive remains available only through DELETE.

          owner_wake: Defaults to final.

          recording_enabled: Deprecated compatibility field. true maps to recordingPolicy.mode="flow"; false
              maps to "off".

          trigger: Trigger edits applied in the same transaction as the flow fields and `actions`.
              Same rules as PATCH /triggers/{triggerId}. A trigger shared with another routine
              is copied for this routine first. Mutually exclusive with `triggerId`.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not flow_id:
            raise ValueError(f"Expected a non-empty value for `flow_id` but received {flow_id!r}")
        return self._patch(
            path_template("/flows/{flow_id}", flow_id=flow_id),
            body=maybe_transform(
                {
                    "actions": actions,
                    "cooldown_scope": cooldown_scope,
                    "cooldown_seconds": cooldown_seconds,
                    "delivery": delivery,
                    "description": description,
                    "device_ids": device_ids,
                    "enabled": enabled,
                    "health_monitoring_enabled": health_monitoring_enabled,
                    "lifecycle_status": lifecycle_status,
                    "name": name,
                    "notify_on_failure": notify_on_failure,
                    "notify_on_success": notify_on_success,
                    "notify_webhook_id": notify_webhook_id,
                    "owner_wake": owner_wake,
                    "recording_enabled": recording_enabled,
                    "recording_policy": recording_policy,
                    "save_sandbox_logs": save_sandbox_logs,
                    "self_healing_enabled": self_healing_enabled,
                    "self_healing_max_attempts": self_healing_max_attempts,
                    "trigger": trigger,
                    "trigger_id": trigger_id,
                },
                flow_update_params.FlowUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=FlowUpdateResponse,
        )

    @typing_extensions.deprecated("deprecated")
    def list(
        self,
        *,
        agent_id: List[Union[str, Literal["unassigned"]]] | Omit = omit,
        created_by: str | Omit = omit,
        enabled: Literal["true", "false"] | Omit = omit,
        mine: Literal["true", "false"] | Omit = omit,
        order_by: Literal["name", "createdAt", "updatedAt"] | Omit = omit,
        order_by_direction: Literal["asc", "desc"] | Omit = omit,
        page: int | Omit = omit,
        page_size: int | Omit = omit,
        search: str | Omit = omit,
        status: List[Literal["healthy", "failing", "blocked"]] | Omit = omit,
        trigger_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> FlowListResponse:
        """Return a paginated list of flows.

        Supports filtering by `agentId` (UUID or
        `unassigned`; omit for all buckets), `triggerId`, `enabled`, one or more health
        `status` values (healthy, failing, blocked), `mine` (flows created by the
        calling actor), `createdBy` (flows created by a given actor id — mutually
        exclusive with `mine`), plus free-text `search` and ordering.

        Args:
          agent_id: Only include flows in these agent buckets (agent UUIDs or unassigned).
              Comma-separated, at most 100.

          enabled: Only include flows with this enabled state.

          mine: Only include flows created by you.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get(
            "/flows",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "agent_id": agent_id,
                        "created_by": created_by,
                        "enabled": enabled,
                        "mine": mine,
                        "order_by": order_by,
                        "order_by_direction": order_by_direction,
                        "page": page,
                        "page_size": page_size,
                        "search": search,
                        "status": status,
                        "trigger_id": trigger_id,
                    },
                    flow_list_params.FlowListParams,
                ),
            ),
            cast_to=FlowListResponse,
        )

    @typing_extensions.deprecated("deprecated")
    def delete(
        self,
        flow_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> FlowDeleteResponse:
        """Terminally archive a flow by its ID.

        Archived flows cannot be restored and are
        hidden from customer reads. Repeating the request is idempotent for the owner.
        Files saved by its runs are deleted with it.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not flow_id:
            raise ValueError(f"Expected a non-empty value for `flow_id` but received {flow_id!r}")
        return self._delete(
            path_template("/flows/{flow_id}", flow_id=flow_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=FlowDeleteResponse,
        )

    @typing_extensions.deprecated("deprecated")
    def activate(
        self,
        flow_id: str,
        *,
        verification_execution_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> FlowActivateResponse:
        """
        The verified activation path used by agent deploys: first run POST
        /flows/{flowId}/verify, then activate the disabled flow only when the supplied
        verification execution succeeded and the flow graph has not changed since
        verification. A fresh successful verification also clears an existing block
        atomically with activation after all bound devices pass the same existence check
        as unblock. An unavailable device returns 400 still_broken and preserves the
        block. A block or graph edit after verification began makes it stale. Repeating
        activation is idempotent for an already-enabled healthy flow. Alternatively, the
        owner can enable a routine with at least one step directly through PATCH
        /flows/{flowId} using `enabled: true` or `lifecycleStatus: "enabled"`, without
        verification.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not flow_id:
            raise ValueError(f"Expected a non-empty value for `flow_id` but received {flow_id!r}")
        return self._post(
            path_template("/flows/{flow_id}/activate", flow_id=flow_id),
            body=maybe_transform(
                {"verification_execution_id": verification_execution_id}, flow_activate_params.FlowActivateParams
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=FlowActivateResponse,
        )

    @typing_extensions.deprecated("deprecated")
    def capacity(
        self,
        *,
        agent_id: Union[str, Literal["unassigned"]] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> FlowCapacityResponse:
        """
        Returns the environment routine limit and remaining capacity for this owner and
        agent bucket, counting enabled and disabled non-deleted flows. Omit agentId (or
        use unassigned) for the unassigned bucket. This is advisory; create and clone
        enforce admission under a bucket lock.

        Args:
          agent_id: Agent bucket UUID or unassigned. Omit on list to include every bucket; omit on
              capacity for unassigned.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get(
            "/flows/capacity",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform({"agent_id": agent_id}, flow_capacity_params.FlowCapacityParams),
            ),
            cast_to=FlowCapacityResponse,
        )

    @typing_extensions.deprecated("deprecated")
    def clone(
        self,
        flow_id: str,
        *,
        device_ids: SequenceNotStr[str] | Omit = omit,
        name: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> FlowCloneResponse:
        """Create a copy of an existing flow, including its actions and settings.

        The copy
        gets its own copy of the trigger (same activation, schedule, timezone, event
        type, conditions, payload schema and payload) with a new trigger id, so editing
        one flow's trigger never changes the other. The optional body can override the
        new flow's `name` and target `deviceIds`. Returns 404 if the source flow does
        not exist.

        Supports an optional `Idempotency-Key` header (1-255 printable ASCII
        characters). Replays with the same key and an identical body return the original
        201; a changed body under the same key returns 422 `idempotency_key_reused`.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not flow_id:
            raise ValueError(f"Expected a non-empty value for `flow_id` but received {flow_id!r}")
        return self._post(
            path_template("/flows/{flow_id}/clone", flow_id=flow_id),
            body=maybe_transform(
                {
                    "device_ids": device_ids,
                    "name": name,
                },
                flow_clone_params.FlowCloneParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=FlowCloneResponse,
        )

    @typing_extensions.deprecated("deprecated")
    def create_from_document(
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
    ) -> FlowCreateFromDocumentResponse:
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
            "/flows/document",
            body=maybe_transform({"document": document}, flow_create_from_document_params.FlowCreateFromDocumentParams),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=FlowCreateFromDocumentResponse,
        )

    @typing_extensions.deprecated("deprecated")
    def delivery_options(
        self,
        flow_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> FlowDeliveryOptionsResponse:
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
            path_template("/flows/{flow_id}/delivery-options", flow_id=flow_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=FlowDeliveryOptionsResponse,
        )

    @typing_extensions.deprecated("deprecated")
    def document_schema(
        self,
        *,
        profile: Literal["agent_routine"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> FlowDocumentSchemaResponse:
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
            "/flows/document-schema",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform({"profile": profile}, flow_document_schema_params.FlowDocumentSchemaParams),
            ),
            cast_to=FlowDocumentSchemaResponse,
        )

    @typing_extensions.deprecated("deprecated")
    def dry_run(
        self,
        flow_id: str,
        *,
        payload: Dict[str, object] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> FlowDryRunResponse:
        """
        Simulate this flow firing without storing events, enqueuing jobs, or consuming
        cooldown/rate-limit slots.

        Checks referenced Serverless Functions for owner access and version usability. A
        missing or not-ready function makes validation invalid and the manual test not
        ready. A transient function-check dependency failure returns 503
        service_unavailable.

        Works for every trigger activation type:

        - `event`: validates the payload against the event catalog schema and evaluates
          the trigger conditions.
        - `custom`: validates the payload against the custom payload schema (conditions
          do not apply).
        - `schedule`: overlays request payload fields onto stored trigger inputs,
          validates the result and its step references, and reports the next fire time.

        The response reports `wouldFire` — whether the flow would actually run right now
        — alongside the gates that decide it (enabled, device attached, blocked,
        cooldown). `rateLimited` is informational and is not folded into `wouldFire`.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not flow_id:
            raise ValueError(f"Expected a non-empty value for `flow_id` but received {flow_id!r}")
        return self._post(
            path_template("/flows/{flow_id}/dry-run", flow_id=flow_id),
            body=maybe_transform({"payload": payload}, flow_dry_run_params.FlowDryRunParams),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=FlowDryRunResponse,
        )

    @typing_extensions.deprecated("deprecated")
    def list_repairs(
        self,
        flow_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> FlowListRepairsResponse:
        """
        List self-healing repair episodes

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not flow_id:
            raise ValueError(f"Expected a non-empty value for `flow_id` but received {flow_id!r}")
        return self._get(
            path_template("/flows/{flow_id}/repairs", flow_id=flow_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=FlowListRepairsResponse,
        )

    @typing_extensions.deprecated("deprecated")
    def replace_document(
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
    ) -> FlowReplaceDocumentResponse:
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
            path_template("/flows/{flow_id}/document", flow_id=flow_id),
            body=maybe_transform({"document": document}, flow_replace_document_params.FlowReplaceDocumentParams),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=FlowReplaceDocumentResponse,
        )

    @typing_extensions.deprecated("deprecated")
    def retrieve_document(
        self,
        flow_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> FlowRetrieveDocumentResponse:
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
            path_template("/flows/{flow_id}/document", flow_id=flow_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=FlowRetrieveDocumentResponse,
        )

    @typing_extensions.deprecated("deprecated")
    def retrieve_repair(
        self,
        episode_id: str,
        *,
        flow_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> FlowRetrieveRepairResponse:
        """
        Get a self-healing repair episode

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not flow_id:
            raise ValueError(f"Expected a non-empty value for `flow_id` but received {flow_id!r}")
        if not episode_id:
            raise ValueError(f"Expected a non-empty value for `episode_id` but received {episode_id!r}")
        return self._get(
            path_template("/flows/{flow_id}/repairs/{episode_id}", flow_id=flow_id, episode_id=episode_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=FlowRetrieveRepairResponse,
        )

    @typing_extensions.deprecated("deprecated")
    def run(
        self,
        flow_id: str,
        *,
        capture_screenshots: bool | Omit = omit,
        payload: Dict[str, object] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> FlowRunResponse:
        """
        Immediately enqueue one live execution on every device bound to the flow,
        regardless of whether its trigger is event-based, custom, or scheduled. A
        routine without steps is refused with 409 `flow_has_no_steps`.

        Supports an optional `Idempotency-Key` header (1-255 printable ASCII
        characters). The run identity is derived from the key, so a retry never starts a
        second run. Replays with the same key and an identical body return the original
        status and the original `executionIds`; a changed body under the same key
        returns 422 `idempotency_key_reused`.

        Args:
          capture_screenshots: Record and keep this run's scripts.run screenshots
              (device.screenshot(save=True)) even without flow delivery. Used for a one-off
              proof run.

          payload: For schedule flows, payload fields override stored inputs for this run only.
              Other stored fields are kept.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not flow_id:
            raise ValueError(f"Expected a non-empty value for `flow_id` but received {flow_id!r}")
        return self._post(
            path_template("/flows/{flow_id}/run", flow_id=flow_id),
            body=maybe_transform(
                {
                    "capture_screenshots": capture_screenshots,
                    "payload": payload,
                },
                flow_run_params.FlowRunParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=FlowRunResponse,
        )

    @typing_extensions.deprecated("deprecated")
    def template_context(
        self,
        *,
        template_resolution_version: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> FlowTemplateContextResponse:
        """
        Get flow template context

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get(
            "/flows/template-context",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {"template_resolution_version": template_resolution_version},
                    flow_template_context_params.FlowTemplateContextParams,
                ),
            ),
            cast_to=FlowTemplateContextResponse,
        )

    @typing_extensions.deprecated("deprecated")
    def unblock(
        self,
        flow_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> FlowUnblockResponse:
        """Clear a flow's blocked status after fixing the underlying issue.

        Idempotent: a
        non-blocked flow is returned unchanged, preserving failure evidence and
        timestamps without function or device preflight.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not flow_id:
            raise ValueError(f"Expected a non-empty value for `flow_id` but received {flow_id!r}")
        return self._post(
            path_template("/flows/{flow_id}/unblock", flow_id=flow_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=FlowUnblockResponse,
        )

    @typing_extensions.deprecated("deprecated")
    @overload
    def validate(
        self,
        *,
        actions: Iterable[flow_validate_params.Variant0Action],
        name: str,
        cooldown_scope: Literal["flow", "device"] | Omit = omit,
        cooldown_seconds: Optional[int] | Omit = omit,
        delivery: flow_validate_params.Variant0Delivery | Omit = omit,
        description: str | Omit = omit,
        device_ids: SequenceNotStr[str] | Omit = omit,
        enabled: bool | Omit = omit,
        health_monitoring_enabled: bool | Omit = omit,
        notify_on_failure: bool | Omit = omit,
        notify_on_success: bool | Omit = omit,
        notify_webhook_id: Optional[str] | Omit = omit,
        owner_wake: Literal["final", "off"] | Omit = omit,
        recording_enabled: bool | Omit = omit,
        recording_policy: flow_validate_params.Variant0RecordingPolicy | Omit = omit,
        save_sandbox_logs: bool | Omit = omit,
        self_healing_enabled: bool | Omit = omit,
        self_healing_max_attempts: int | Omit = omit,
        trigger_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> FlowValidateResponse:
        """
        Validate a flow

        Args:
          owner_wake: Defaults to final.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        ...

    @typing_extensions.deprecated("deprecated")
    @overload
    def validate(
        self,
        *,
        draft: flow_validate_params.Variant1Draft,
        agent_id: str | Omit = omit,
        contract: flow_validate_params.Variant1Contract | Omit = omit,
        verify: flow_validate_params.Variant1Verify | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> FlowValidateResponse:
        """
        Validate a flow

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        ...

    @typing_extensions.deprecated("deprecated")
    @required_args(["actions", "name"], ["draft"])
    def validate(
        self,
        *,
        actions: Iterable[flow_validate_params.Variant0Action] | Omit = omit,
        name: str | Omit = omit,
        cooldown_scope: Literal["flow", "device"] | Omit = omit,
        cooldown_seconds: Optional[int] | Omit = omit,
        delivery: flow_validate_params.Variant0Delivery | Omit = omit,
        description: str | Omit = omit,
        device_ids: SequenceNotStr[str] | Omit = omit,
        enabled: bool | Omit = omit,
        health_monitoring_enabled: bool | Omit = omit,
        notify_on_failure: bool | Omit = omit,
        notify_on_success: bool | Omit = omit,
        notify_webhook_id: Optional[str] | Omit = omit,
        owner_wake: Literal["final", "off"] | Omit = omit,
        recording_enabled: bool | Omit = omit,
        recording_policy: flow_validate_params.Variant0RecordingPolicy | Omit = omit,
        save_sandbox_logs: bool | Omit = omit,
        self_healing_enabled: bool | Omit = omit,
        self_healing_max_attempts: int | Omit = omit,
        trigger_id: str | Omit = omit,
        draft: flow_validate_params.Variant1Draft | Omit = omit,
        agent_id: str | Omit = omit,
        contract: flow_validate_params.Variant1Contract | Omit = omit,
        verify: flow_validate_params.Variant1Verify | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> FlowValidateResponse:
        return self._post(
            "/flows/validate",
            body=maybe_transform(
                {
                    "actions": actions,
                    "name": name,
                    "cooldown_scope": cooldown_scope,
                    "cooldown_seconds": cooldown_seconds,
                    "delivery": delivery,
                    "description": description,
                    "device_ids": device_ids,
                    "enabled": enabled,
                    "health_monitoring_enabled": health_monitoring_enabled,
                    "notify_on_failure": notify_on_failure,
                    "notify_on_success": notify_on_success,
                    "notify_webhook_id": notify_webhook_id,
                    "owner_wake": owner_wake,
                    "recording_enabled": recording_enabled,
                    "recording_policy": recording_policy,
                    "save_sandbox_logs": save_sandbox_logs,
                    "self_healing_enabled": self_healing_enabled,
                    "self_healing_max_attempts": self_healing_max_attempts,
                    "trigger_id": trigger_id,
                    "draft": draft,
                    "agent_id": agent_id,
                    "contract": contract,
                    "verify": verify,
                },
                flow_validate_params.FlowValidateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=FlowValidateResponse,
        )

    @typing_extensions.deprecated("deprecated")
    def validate_document(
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
    ) -> FlowValidateDocumentResponse:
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
            "/flows/document/validate",
            body=maybe_transform({"document": document}, flow_validate_document_params.FlowValidateDocumentParams),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=FlowValidateDocumentResponse,
        )

    @typing_extensions.deprecated("deprecated")
    def verify(
        self,
        flow_id: str,
        *,
        invocation_id: str,
        device_id: str | Omit = omit,
        payload: Dict[str, object] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> FlowVerifyResponse:
        """
        Run a bound, deduplicated **verification** of this flow on exactly one device as
        a real run.

        Unlike a normal trigger firing, verification:

        - runs a flow that is `enabled` OR `disabled` (an archived flow returns 404);
        - refuses routines without steps with 409 `flow_has_no_steps`;
        - targets one device (`deviceId`, or the single bound device);
        - is idempotent per `invocationId`: a repeat returns the existing run
          (`deduplicated: true`, HTTP 200) instead of enqueuing another (HTTP 202);
        - never mutates flow health, `lastTriggeredAt`, or the repair loop.

        Per-activation payload gate:

        - `custom`: validates the payload against the custom payload schema (422 on
          failure).
        - `event`: validates the payload against the event catalog schema and evaluates
          the trigger conditions; a failing gate returns 409 `conditions_not_met` with
          the dry-run report.
        - `schedule`: overlays request payload fields onto stored trigger inputs as
          event.payload for this run only.

        Args:
          invocation_id: Client-supplied idempotency key. A repeat request for the same (flow,
              invocationId) returns the existing verification run (`deduplicated: true`,
              HTTP 200) instead of enqueuing another.

          device_id: Device to run the verification on. Must be one the flow is bound to. Optional
              only when the flow is bound to exactly one device (that device is used);
              otherwise required.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not flow_id:
            raise ValueError(f"Expected a non-empty value for `flow_id` but received {flow_id!r}")
        return self._post(
            path_template("/flows/{flow_id}/verify", flow_id=flow_id),
            body=maybe_transform(
                {
                    "invocation_id": invocation_id,
                    "device_id": device_id,
                    "payload": payload,
                },
                flow_verify_params.FlowVerifyParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=FlowVerifyResponse,
        )


class AsyncFlowsResource(AsyncAPIResource):
    @cached_property
    def scheduled_runs(self) -> AsyncScheduledRunsResource:
        return AsyncScheduledRunsResource(self._client)

    @cached_property
    def actions(self) -> AsyncActionsResource:
        return AsyncActionsResource(self._client)

    @cached_property
    def state(self) -> AsyncStateResource:
        return AsyncStateResource(self._client)

    @cached_property
    def with_raw_response(self) -> AsyncFlowsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/droidrun/mobilerun-sdk-python#accessing-raw-response-data-eg-headers
        """
        return AsyncFlowsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncFlowsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/droidrun/mobilerun-sdk-python#with_streaming_response
        """
        return AsyncFlowsResourceWithStreamingResponse(self)

    @typing_extensions.deprecated("deprecated")
    async def create(
        self,
        *,
        name: str,
        actions: Iterable[flow_create_params.Action] | Omit = omit,
        cooldown_scope: Literal["flow", "device"] | Omit = omit,
        cooldown_seconds: Optional[int] | Omit = omit,
        delivery: flow_create_params.Delivery | Omit = omit,
        description: str | Omit = omit,
        device_ids: SequenceNotStr[str] | Omit = omit,
        enabled: bool | Omit = omit,
        health_monitoring_enabled: bool | Omit = omit,
        notify_on_failure: bool | Omit = omit,
        notify_on_success: bool | Omit = omit,
        notify_webhook_id: Optional[str] | Omit = omit,
        owner_wake: Literal["final", "off"] | Omit = omit,
        recording_enabled: bool | Omit = omit,
        recording_policy: flow_create_params.RecordingPolicy | Omit = omit,
        save_sandbox_logs: bool | Omit = omit,
        self_healing_enabled: bool | Omit = omit,
        self_healing_max_attempts: int | Omit = omit,
        trigger: flow_create_params.Trigger | Omit = omit,
        trigger_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> FlowCreateResponse:
        """Create a flow that binds a trigger to an ordered list of actions.

        Send either
        `triggerId` (an existing trigger) or `trigger` (a new trigger created with the
        flow in one transaction; if the create fails no trigger is left behind). The
        list may be empty or omitted: a routine without steps is stored disabled and
        cannot be enabled, run or verified until it has a step. Enabling it returns 400
        with "Add a step before enabling this routine". Optional settings include target
        `deviceIds`, a cooldown (`cooldownSeconds`/`cooldownScope`), and webhook
        notifications on success or failure.

        Supports an optional `Idempotency-Key` header (1-255 printable ASCII
        characters). Replays with the same key and an identical body return the original
        201; a changed body under the same key returns 422 `idempotency_key_reused`.

        Args:
          enabled: Defaults to true when steps exist. A routine without steps is created disabled;
              explicit true is rejected.

          owner_wake: Defaults to final.

          trigger: Trigger created together with the flow in one transaction. Send either
              `triggerId` or `trigger`.

          trigger_id: Existing trigger to bind. Public create takes either `triggerId` or `trigger`.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        return await self._post(
            "/flows",
            body=await async_maybe_transform(
                {
                    "name": name,
                    "actions": actions,
                    "cooldown_scope": cooldown_scope,
                    "cooldown_seconds": cooldown_seconds,
                    "delivery": delivery,
                    "description": description,
                    "device_ids": device_ids,
                    "enabled": enabled,
                    "health_monitoring_enabled": health_monitoring_enabled,
                    "notify_on_failure": notify_on_failure,
                    "notify_on_success": notify_on_success,
                    "notify_webhook_id": notify_webhook_id,
                    "owner_wake": owner_wake,
                    "recording_enabled": recording_enabled,
                    "recording_policy": recording_policy,
                    "save_sandbox_logs": save_sandbox_logs,
                    "self_healing_enabled": self_healing_enabled,
                    "self_healing_max_attempts": self_healing_max_attempts,
                    "trigger": trigger,
                    "trigger_id": trigger_id,
                },
                flow_create_params.FlowCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=FlowCreateResponse,
        )

    @typing_extensions.deprecated("deprecated")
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
    ) -> FlowRetrieveResponse:
        """
        Fetch a single flow by its ID, including its trigger binding, configuration, and
        current status. Returns 404 if no flow matches.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not flow_id:
            raise ValueError(f"Expected a non-empty value for `flow_id` but received {flow_id!r}")
        return await self._get(
            path_template("/flows/{flow_id}", flow_id=flow_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=FlowRetrieveResponse,
        )

    @typing_extensions.deprecated("deprecated")
    async def update(
        self,
        flow_id: str,
        *,
        actions: Iterable[flow_update_params.Action] | Omit = omit,
        cooldown_scope: Literal["flow", "device"] | Omit = omit,
        cooldown_seconds: Optional[int] | Omit = omit,
        delivery: Optional[flow_update_params.Delivery] | Omit = omit,
        description: str | Omit = omit,
        device_ids: SequenceNotStr[str] | Omit = omit,
        enabled: bool | Omit = omit,
        health_monitoring_enabled: bool | Omit = omit,
        lifecycle_status: Literal["enabled", "disabled"] | Omit = omit,
        name: str | Omit = omit,
        notify_on_failure: bool | Omit = omit,
        notify_on_success: bool | Omit = omit,
        notify_webhook_id: Optional[str] | Omit = omit,
        owner_wake: Literal["final", "off"] | Omit = omit,
        recording_enabled: bool | Omit = omit,
        recording_policy: flow_update_params.RecordingPolicy | Omit = omit,
        save_sandbox_logs: bool | Omit = omit,
        self_healing_enabled: bool | Omit = omit,
        self_healing_max_attempts: int | Omit = omit,
        trigger: flow_update_params.Trigger | Omit = omit,
        trigger_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> FlowUpdateResponse:
        """
        Partially update a flow's settings — name, trigger binding, enabled state,
        target devices, cooldown, or notifications; all fields are optional. `trigger`
        (same rules as PATCH /triggers/{triggerId}) and `actions` (same rules as PUT
        /flows/{flowId}/actions) save the whole routine in one request: everything is
        applied in one transaction, so a rejected part leaves the flow, trigger and
        steps unchanged. A trigger shared with another routine is copied for this
        routine before it is edited; the response `triggerId` is then the new trigger.
        `trigger` and `triggerId` are mutually exclusive. The owner can enable a routine
        directly with `enabled: true` or `lifecycleStatus: "enabled"`, without
        verification; at least one step is required. For the verified path used by agent
        deploys, use POST /flows/{flowId}/verify then POST /flows/{flowId}/activate
        instead. Returns 404 if the flow does not exist.

        Args:
          actions: Replaces the whole step list in the same transaction (same rules as PUT
              /flows/{flowId}/actions). Omit to leave the steps untouched.

          lifecycle_status: Set the visible agent lifecycle. Archive remains available only through DELETE.

          owner_wake: Defaults to final.

          recording_enabled: Deprecated compatibility field. true maps to recordingPolicy.mode="flow"; false
              maps to "off".

          trigger: Trigger edits applied in the same transaction as the flow fields and `actions`.
              Same rules as PATCH /triggers/{triggerId}. A trigger shared with another routine
              is copied for this routine first. Mutually exclusive with `triggerId`.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not flow_id:
            raise ValueError(f"Expected a non-empty value for `flow_id` but received {flow_id!r}")
        return await self._patch(
            path_template("/flows/{flow_id}", flow_id=flow_id),
            body=await async_maybe_transform(
                {
                    "actions": actions,
                    "cooldown_scope": cooldown_scope,
                    "cooldown_seconds": cooldown_seconds,
                    "delivery": delivery,
                    "description": description,
                    "device_ids": device_ids,
                    "enabled": enabled,
                    "health_monitoring_enabled": health_monitoring_enabled,
                    "lifecycle_status": lifecycle_status,
                    "name": name,
                    "notify_on_failure": notify_on_failure,
                    "notify_on_success": notify_on_success,
                    "notify_webhook_id": notify_webhook_id,
                    "owner_wake": owner_wake,
                    "recording_enabled": recording_enabled,
                    "recording_policy": recording_policy,
                    "save_sandbox_logs": save_sandbox_logs,
                    "self_healing_enabled": self_healing_enabled,
                    "self_healing_max_attempts": self_healing_max_attempts,
                    "trigger": trigger,
                    "trigger_id": trigger_id,
                },
                flow_update_params.FlowUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=FlowUpdateResponse,
        )

    @typing_extensions.deprecated("deprecated")
    async def list(
        self,
        *,
        agent_id: List[Union[str, Literal["unassigned"]]] | Omit = omit,
        created_by: str | Omit = omit,
        enabled: Literal["true", "false"] | Omit = omit,
        mine: Literal["true", "false"] | Omit = omit,
        order_by: Literal["name", "createdAt", "updatedAt"] | Omit = omit,
        order_by_direction: Literal["asc", "desc"] | Omit = omit,
        page: int | Omit = omit,
        page_size: int | Omit = omit,
        search: str | Omit = omit,
        status: List[Literal["healthy", "failing", "blocked"]] | Omit = omit,
        trigger_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> FlowListResponse:
        """Return a paginated list of flows.

        Supports filtering by `agentId` (UUID or
        `unassigned`; omit for all buckets), `triggerId`, `enabled`, one or more health
        `status` values (healthy, failing, blocked), `mine` (flows created by the
        calling actor), `createdBy` (flows created by a given actor id — mutually
        exclusive with `mine`), plus free-text `search` and ordering.

        Args:
          agent_id: Only include flows in these agent buckets (agent UUIDs or unassigned).
              Comma-separated, at most 100.

          enabled: Only include flows with this enabled state.

          mine: Only include flows created by you.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._get(
            "/flows",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "agent_id": agent_id,
                        "created_by": created_by,
                        "enabled": enabled,
                        "mine": mine,
                        "order_by": order_by,
                        "order_by_direction": order_by_direction,
                        "page": page,
                        "page_size": page_size,
                        "search": search,
                        "status": status,
                        "trigger_id": trigger_id,
                    },
                    flow_list_params.FlowListParams,
                ),
            ),
            cast_to=FlowListResponse,
        )

    @typing_extensions.deprecated("deprecated")
    async def delete(
        self,
        flow_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> FlowDeleteResponse:
        """Terminally archive a flow by its ID.

        Archived flows cannot be restored and are
        hidden from customer reads. Repeating the request is idempotent for the owner.
        Files saved by its runs are deleted with it.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not flow_id:
            raise ValueError(f"Expected a non-empty value for `flow_id` but received {flow_id!r}")
        return await self._delete(
            path_template("/flows/{flow_id}", flow_id=flow_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=FlowDeleteResponse,
        )

    @typing_extensions.deprecated("deprecated")
    async def activate(
        self,
        flow_id: str,
        *,
        verification_execution_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> FlowActivateResponse:
        """
        The verified activation path used by agent deploys: first run POST
        /flows/{flowId}/verify, then activate the disabled flow only when the supplied
        verification execution succeeded and the flow graph has not changed since
        verification. A fresh successful verification also clears an existing block
        atomically with activation after all bound devices pass the same existence check
        as unblock. An unavailable device returns 400 still_broken and preserves the
        block. A block or graph edit after verification began makes it stale. Repeating
        activation is idempotent for an already-enabled healthy flow. Alternatively, the
        owner can enable a routine with at least one step directly through PATCH
        /flows/{flowId} using `enabled: true` or `lifecycleStatus: "enabled"`, without
        verification.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not flow_id:
            raise ValueError(f"Expected a non-empty value for `flow_id` but received {flow_id!r}")
        return await self._post(
            path_template("/flows/{flow_id}/activate", flow_id=flow_id),
            body=await async_maybe_transform(
                {"verification_execution_id": verification_execution_id}, flow_activate_params.FlowActivateParams
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=FlowActivateResponse,
        )

    @typing_extensions.deprecated("deprecated")
    async def capacity(
        self,
        *,
        agent_id: Union[str, Literal["unassigned"]] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> FlowCapacityResponse:
        """
        Returns the environment routine limit and remaining capacity for this owner and
        agent bucket, counting enabled and disabled non-deleted flows. Omit agentId (or
        use unassigned) for the unassigned bucket. This is advisory; create and clone
        enforce admission under a bucket lock.

        Args:
          agent_id: Agent bucket UUID or unassigned. Omit on list to include every bucket; omit on
              capacity for unassigned.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._get(
            "/flows/capacity",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform({"agent_id": agent_id}, flow_capacity_params.FlowCapacityParams),
            ),
            cast_to=FlowCapacityResponse,
        )

    @typing_extensions.deprecated("deprecated")
    async def clone(
        self,
        flow_id: str,
        *,
        device_ids: SequenceNotStr[str] | Omit = omit,
        name: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> FlowCloneResponse:
        """Create a copy of an existing flow, including its actions and settings.

        The copy
        gets its own copy of the trigger (same activation, schedule, timezone, event
        type, conditions, payload schema and payload) with a new trigger id, so editing
        one flow's trigger never changes the other. The optional body can override the
        new flow's `name` and target `deviceIds`. Returns 404 if the source flow does
        not exist.

        Supports an optional `Idempotency-Key` header (1-255 printable ASCII
        characters). Replays with the same key and an identical body return the original
        201; a changed body under the same key returns 422 `idempotency_key_reused`.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not flow_id:
            raise ValueError(f"Expected a non-empty value for `flow_id` but received {flow_id!r}")
        return await self._post(
            path_template("/flows/{flow_id}/clone", flow_id=flow_id),
            body=await async_maybe_transform(
                {
                    "device_ids": device_ids,
                    "name": name,
                },
                flow_clone_params.FlowCloneParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=FlowCloneResponse,
        )

    @typing_extensions.deprecated("deprecated")
    async def create_from_document(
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
    ) -> FlowCreateFromDocumentResponse:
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
            "/flows/document",
            body=await async_maybe_transform(
                {"document": document}, flow_create_from_document_params.FlowCreateFromDocumentParams
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=FlowCreateFromDocumentResponse,
        )

    @typing_extensions.deprecated("deprecated")
    async def delivery_options(
        self,
        flow_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> FlowDeliveryOptionsResponse:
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
            path_template("/flows/{flow_id}/delivery-options", flow_id=flow_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=FlowDeliveryOptionsResponse,
        )

    @typing_extensions.deprecated("deprecated")
    async def document_schema(
        self,
        *,
        profile: Literal["agent_routine"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> FlowDocumentSchemaResponse:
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
            "/flows/document-schema",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {"profile": profile}, flow_document_schema_params.FlowDocumentSchemaParams
                ),
            ),
            cast_to=FlowDocumentSchemaResponse,
        )

    @typing_extensions.deprecated("deprecated")
    async def dry_run(
        self,
        flow_id: str,
        *,
        payload: Dict[str, object] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> FlowDryRunResponse:
        """
        Simulate this flow firing without storing events, enqueuing jobs, or consuming
        cooldown/rate-limit slots.

        Checks referenced Serverless Functions for owner access and version usability. A
        missing or not-ready function makes validation invalid and the manual test not
        ready. A transient function-check dependency failure returns 503
        service_unavailable.

        Works for every trigger activation type:

        - `event`: validates the payload against the event catalog schema and evaluates
          the trigger conditions.
        - `custom`: validates the payload against the custom payload schema (conditions
          do not apply).
        - `schedule`: overlays request payload fields onto stored trigger inputs,
          validates the result and its step references, and reports the next fire time.

        The response reports `wouldFire` — whether the flow would actually run right now
        — alongside the gates that decide it (enabled, device attached, blocked,
        cooldown). `rateLimited` is informational and is not folded into `wouldFire`.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not flow_id:
            raise ValueError(f"Expected a non-empty value for `flow_id` but received {flow_id!r}")
        return await self._post(
            path_template("/flows/{flow_id}/dry-run", flow_id=flow_id),
            body=await async_maybe_transform({"payload": payload}, flow_dry_run_params.FlowDryRunParams),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=FlowDryRunResponse,
        )

    @typing_extensions.deprecated("deprecated")
    async def list_repairs(
        self,
        flow_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> FlowListRepairsResponse:
        """
        List self-healing repair episodes

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not flow_id:
            raise ValueError(f"Expected a non-empty value for `flow_id` but received {flow_id!r}")
        return await self._get(
            path_template("/flows/{flow_id}/repairs", flow_id=flow_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=FlowListRepairsResponse,
        )

    @typing_extensions.deprecated("deprecated")
    async def replace_document(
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
    ) -> FlowReplaceDocumentResponse:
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
            path_template("/flows/{flow_id}/document", flow_id=flow_id),
            body=await async_maybe_transform(
                {"document": document}, flow_replace_document_params.FlowReplaceDocumentParams
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=FlowReplaceDocumentResponse,
        )

    @typing_extensions.deprecated("deprecated")
    async def retrieve_document(
        self,
        flow_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> FlowRetrieveDocumentResponse:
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
            path_template("/flows/{flow_id}/document", flow_id=flow_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=FlowRetrieveDocumentResponse,
        )

    @typing_extensions.deprecated("deprecated")
    async def retrieve_repair(
        self,
        episode_id: str,
        *,
        flow_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> FlowRetrieveRepairResponse:
        """
        Get a self-healing repair episode

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not flow_id:
            raise ValueError(f"Expected a non-empty value for `flow_id` but received {flow_id!r}")
        if not episode_id:
            raise ValueError(f"Expected a non-empty value for `episode_id` but received {episode_id!r}")
        return await self._get(
            path_template("/flows/{flow_id}/repairs/{episode_id}", flow_id=flow_id, episode_id=episode_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=FlowRetrieveRepairResponse,
        )

    @typing_extensions.deprecated("deprecated")
    async def run(
        self,
        flow_id: str,
        *,
        capture_screenshots: bool | Omit = omit,
        payload: Dict[str, object] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> FlowRunResponse:
        """
        Immediately enqueue one live execution on every device bound to the flow,
        regardless of whether its trigger is event-based, custom, or scheduled. A
        routine without steps is refused with 409 `flow_has_no_steps`.

        Supports an optional `Idempotency-Key` header (1-255 printable ASCII
        characters). The run identity is derived from the key, so a retry never starts a
        second run. Replays with the same key and an identical body return the original
        status and the original `executionIds`; a changed body under the same key
        returns 422 `idempotency_key_reused`.

        Args:
          capture_screenshots: Record and keep this run's scripts.run screenshots
              (device.screenshot(save=True)) even without flow delivery. Used for a one-off
              proof run.

          payload: For schedule flows, payload fields override stored inputs for this run only.
              Other stored fields are kept.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not flow_id:
            raise ValueError(f"Expected a non-empty value for `flow_id` but received {flow_id!r}")
        return await self._post(
            path_template("/flows/{flow_id}/run", flow_id=flow_id),
            body=await async_maybe_transform(
                {
                    "capture_screenshots": capture_screenshots,
                    "payload": payload,
                },
                flow_run_params.FlowRunParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=FlowRunResponse,
        )

    @typing_extensions.deprecated("deprecated")
    async def template_context(
        self,
        *,
        template_resolution_version: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> FlowTemplateContextResponse:
        """
        Get flow template context

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._get(
            "/flows/template-context",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {"template_resolution_version": template_resolution_version},
                    flow_template_context_params.FlowTemplateContextParams,
                ),
            ),
            cast_to=FlowTemplateContextResponse,
        )

    @typing_extensions.deprecated("deprecated")
    async def unblock(
        self,
        flow_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> FlowUnblockResponse:
        """Clear a flow's blocked status after fixing the underlying issue.

        Idempotent: a
        non-blocked flow is returned unchanged, preserving failure evidence and
        timestamps without function or device preflight.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not flow_id:
            raise ValueError(f"Expected a non-empty value for `flow_id` but received {flow_id!r}")
        return await self._post(
            path_template("/flows/{flow_id}/unblock", flow_id=flow_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=FlowUnblockResponse,
        )

    @typing_extensions.deprecated("deprecated")
    @overload
    async def validate(
        self,
        *,
        actions: Iterable[flow_validate_params.Variant0Action],
        name: str,
        cooldown_scope: Literal["flow", "device"] | Omit = omit,
        cooldown_seconds: Optional[int] | Omit = omit,
        delivery: flow_validate_params.Variant0Delivery | Omit = omit,
        description: str | Omit = omit,
        device_ids: SequenceNotStr[str] | Omit = omit,
        enabled: bool | Omit = omit,
        health_monitoring_enabled: bool | Omit = omit,
        notify_on_failure: bool | Omit = omit,
        notify_on_success: bool | Omit = omit,
        notify_webhook_id: Optional[str] | Omit = omit,
        owner_wake: Literal["final", "off"] | Omit = omit,
        recording_enabled: bool | Omit = omit,
        recording_policy: flow_validate_params.Variant0RecordingPolicy | Omit = omit,
        save_sandbox_logs: bool | Omit = omit,
        self_healing_enabled: bool | Omit = omit,
        self_healing_max_attempts: int | Omit = omit,
        trigger_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> FlowValidateResponse:
        """
        Validate a flow

        Args:
          owner_wake: Defaults to final.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        ...

    @typing_extensions.deprecated("deprecated")
    @overload
    async def validate(
        self,
        *,
        draft: flow_validate_params.Variant1Draft,
        agent_id: str | Omit = omit,
        contract: flow_validate_params.Variant1Contract | Omit = omit,
        verify: flow_validate_params.Variant1Verify | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> FlowValidateResponse:
        """
        Validate a flow

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        ...

    @typing_extensions.deprecated("deprecated")
    @required_args(["actions", "name"], ["draft"])
    async def validate(
        self,
        *,
        actions: Iterable[flow_validate_params.Variant0Action] | Omit = omit,
        name: str | Omit = omit,
        cooldown_scope: Literal["flow", "device"] | Omit = omit,
        cooldown_seconds: Optional[int] | Omit = omit,
        delivery: flow_validate_params.Variant0Delivery | Omit = omit,
        description: str | Omit = omit,
        device_ids: SequenceNotStr[str] | Omit = omit,
        enabled: bool | Omit = omit,
        health_monitoring_enabled: bool | Omit = omit,
        notify_on_failure: bool | Omit = omit,
        notify_on_success: bool | Omit = omit,
        notify_webhook_id: Optional[str] | Omit = omit,
        owner_wake: Literal["final", "off"] | Omit = omit,
        recording_enabled: bool | Omit = omit,
        recording_policy: flow_validate_params.Variant0RecordingPolicy | Omit = omit,
        save_sandbox_logs: bool | Omit = omit,
        self_healing_enabled: bool | Omit = omit,
        self_healing_max_attempts: int | Omit = omit,
        trigger_id: str | Omit = omit,
        draft: flow_validate_params.Variant1Draft | Omit = omit,
        agent_id: str | Omit = omit,
        contract: flow_validate_params.Variant1Contract | Omit = omit,
        verify: flow_validate_params.Variant1Verify | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> FlowValidateResponse:
        return await self._post(
            "/flows/validate",
            body=await async_maybe_transform(
                {
                    "actions": actions,
                    "name": name,
                    "cooldown_scope": cooldown_scope,
                    "cooldown_seconds": cooldown_seconds,
                    "delivery": delivery,
                    "description": description,
                    "device_ids": device_ids,
                    "enabled": enabled,
                    "health_monitoring_enabled": health_monitoring_enabled,
                    "notify_on_failure": notify_on_failure,
                    "notify_on_success": notify_on_success,
                    "notify_webhook_id": notify_webhook_id,
                    "owner_wake": owner_wake,
                    "recording_enabled": recording_enabled,
                    "recording_policy": recording_policy,
                    "save_sandbox_logs": save_sandbox_logs,
                    "self_healing_enabled": self_healing_enabled,
                    "self_healing_max_attempts": self_healing_max_attempts,
                    "trigger_id": trigger_id,
                    "draft": draft,
                    "agent_id": agent_id,
                    "contract": contract,
                    "verify": verify,
                },
                flow_validate_params.FlowValidateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=FlowValidateResponse,
        )

    @typing_extensions.deprecated("deprecated")
    async def validate_document(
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
    ) -> FlowValidateDocumentResponse:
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
            "/flows/document/validate",
            body=await async_maybe_transform(
                {"document": document}, flow_validate_document_params.FlowValidateDocumentParams
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=FlowValidateDocumentResponse,
        )

    @typing_extensions.deprecated("deprecated")
    async def verify(
        self,
        flow_id: str,
        *,
        invocation_id: str,
        device_id: str | Omit = omit,
        payload: Dict[str, object] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> FlowVerifyResponse:
        """
        Run a bound, deduplicated **verification** of this flow on exactly one device as
        a real run.

        Unlike a normal trigger firing, verification:

        - runs a flow that is `enabled` OR `disabled` (an archived flow returns 404);
        - refuses routines without steps with 409 `flow_has_no_steps`;
        - targets one device (`deviceId`, or the single bound device);
        - is idempotent per `invocationId`: a repeat returns the existing run
          (`deduplicated: true`, HTTP 200) instead of enqueuing another (HTTP 202);
        - never mutates flow health, `lastTriggeredAt`, or the repair loop.

        Per-activation payload gate:

        - `custom`: validates the payload against the custom payload schema (422 on
          failure).
        - `event`: validates the payload against the event catalog schema and evaluates
          the trigger conditions; a failing gate returns 409 `conditions_not_met` with
          the dry-run report.
        - `schedule`: overlays request payload fields onto stored trigger inputs as
          event.payload for this run only.

        Args:
          invocation_id: Client-supplied idempotency key. A repeat request for the same (flow,
              invocationId) returns the existing verification run (`deduplicated: true`,
              HTTP 200) instead of enqueuing another.

          device_id: Device to run the verification on. Must be one the flow is bound to. Optional
              only when the flow is bound to exactly one device (that device is used);
              otherwise required.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not flow_id:
            raise ValueError(f"Expected a non-empty value for `flow_id` but received {flow_id!r}")
        return await self._post(
            path_template("/flows/{flow_id}/verify", flow_id=flow_id),
            body=await async_maybe_transform(
                {
                    "invocation_id": invocation_id,
                    "device_id": device_id,
                    "payload": payload,
                },
                flow_verify_params.FlowVerifyParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=FlowVerifyResponse,
        )


class FlowsResourceWithRawResponse:
    def __init__(self, flows: FlowsResource) -> None:
        self._flows = flows

        self.create = (  # pyright: ignore[reportDeprecated]
            to_raw_response_wrapper(
                flows.create,  # pyright: ignore[reportDeprecated],
            )
        )
        self.retrieve = (  # pyright: ignore[reportDeprecated]
            to_raw_response_wrapper(
                flows.retrieve,  # pyright: ignore[reportDeprecated],
            )
        )
        self.update = (  # pyright: ignore[reportDeprecated]
            to_raw_response_wrapper(
                flows.update,  # pyright: ignore[reportDeprecated],
            )
        )
        self.list = (  # pyright: ignore[reportDeprecated]
            to_raw_response_wrapper(
                flows.list,  # pyright: ignore[reportDeprecated],
            )
        )
        self.delete = (  # pyright: ignore[reportDeprecated]
            to_raw_response_wrapper(
                flows.delete,  # pyright: ignore[reportDeprecated],
            )
        )
        self.activate = (  # pyright: ignore[reportDeprecated]
            to_raw_response_wrapper(
                flows.activate,  # pyright: ignore[reportDeprecated],
            )
        )
        self.capacity = (  # pyright: ignore[reportDeprecated]
            to_raw_response_wrapper(
                flows.capacity,  # pyright: ignore[reportDeprecated],
            )
        )
        self.clone = (  # pyright: ignore[reportDeprecated]
            to_raw_response_wrapper(
                flows.clone,  # pyright: ignore[reportDeprecated],
            )
        )
        self.create_from_document = (  # pyright: ignore[reportDeprecated]
            to_raw_response_wrapper(
                flows.create_from_document,  # pyright: ignore[reportDeprecated],
            )
        )
        self.delivery_options = (  # pyright: ignore[reportDeprecated]
            to_raw_response_wrapper(
                flows.delivery_options,  # pyright: ignore[reportDeprecated],
            )
        )
        self.document_schema = (  # pyright: ignore[reportDeprecated]
            to_raw_response_wrapper(
                flows.document_schema,  # pyright: ignore[reportDeprecated],
            )
        )
        self.dry_run = (  # pyright: ignore[reportDeprecated]
            to_raw_response_wrapper(
                flows.dry_run,  # pyright: ignore[reportDeprecated],
            )
        )
        self.list_repairs = (  # pyright: ignore[reportDeprecated]
            to_raw_response_wrapper(
                flows.list_repairs,  # pyright: ignore[reportDeprecated],
            )
        )
        self.replace_document = (  # pyright: ignore[reportDeprecated]
            to_raw_response_wrapper(
                flows.replace_document,  # pyright: ignore[reportDeprecated],
            )
        )
        self.retrieve_document = (  # pyright: ignore[reportDeprecated]
            to_raw_response_wrapper(
                flows.retrieve_document,  # pyright: ignore[reportDeprecated],
            )
        )
        self.retrieve_repair = (  # pyright: ignore[reportDeprecated]
            to_raw_response_wrapper(
                flows.retrieve_repair,  # pyright: ignore[reportDeprecated],
            )
        )
        self.run = (  # pyright: ignore[reportDeprecated]
            to_raw_response_wrapper(
                flows.run,  # pyright: ignore[reportDeprecated],
            )
        )
        self.template_context = (  # pyright: ignore[reportDeprecated]
            to_raw_response_wrapper(
                flows.template_context,  # pyright: ignore[reportDeprecated],
            )
        )
        self.unblock = (  # pyright: ignore[reportDeprecated]
            to_raw_response_wrapper(
                flows.unblock,  # pyright: ignore[reportDeprecated],
            )
        )
        self.validate = (  # pyright: ignore[reportDeprecated]
            to_raw_response_wrapper(
                flows.validate,  # pyright: ignore[reportDeprecated],
            )
        )
        self.validate_document = (  # pyright: ignore[reportDeprecated]
            to_raw_response_wrapper(
                flows.validate_document,  # pyright: ignore[reportDeprecated],
            )
        )
        self.verify = (  # pyright: ignore[reportDeprecated]
            to_raw_response_wrapper(
                flows.verify,  # pyright: ignore[reportDeprecated],
            )
        )

    @cached_property
    def scheduled_runs(self) -> ScheduledRunsResourceWithRawResponse:
        return ScheduledRunsResourceWithRawResponse(self._flows.scheduled_runs)

    @cached_property
    def actions(self) -> ActionsResourceWithRawResponse:
        return ActionsResourceWithRawResponse(self._flows.actions)

    @cached_property
    def state(self) -> StateResourceWithRawResponse:
        return StateResourceWithRawResponse(self._flows.state)


class AsyncFlowsResourceWithRawResponse:
    def __init__(self, flows: AsyncFlowsResource) -> None:
        self._flows = flows

        self.create = (  # pyright: ignore[reportDeprecated]
            async_to_raw_response_wrapper(
                flows.create,  # pyright: ignore[reportDeprecated],
            )
        )
        self.retrieve = (  # pyright: ignore[reportDeprecated]
            async_to_raw_response_wrapper(
                flows.retrieve,  # pyright: ignore[reportDeprecated],
            )
        )
        self.update = (  # pyright: ignore[reportDeprecated]
            async_to_raw_response_wrapper(
                flows.update,  # pyright: ignore[reportDeprecated],
            )
        )
        self.list = (  # pyright: ignore[reportDeprecated]
            async_to_raw_response_wrapper(
                flows.list,  # pyright: ignore[reportDeprecated],
            )
        )
        self.delete = (  # pyright: ignore[reportDeprecated]
            async_to_raw_response_wrapper(
                flows.delete,  # pyright: ignore[reportDeprecated],
            )
        )
        self.activate = (  # pyright: ignore[reportDeprecated]
            async_to_raw_response_wrapper(
                flows.activate,  # pyright: ignore[reportDeprecated],
            )
        )
        self.capacity = (  # pyright: ignore[reportDeprecated]
            async_to_raw_response_wrapper(
                flows.capacity,  # pyright: ignore[reportDeprecated],
            )
        )
        self.clone = (  # pyright: ignore[reportDeprecated]
            async_to_raw_response_wrapper(
                flows.clone,  # pyright: ignore[reportDeprecated],
            )
        )
        self.create_from_document = (  # pyright: ignore[reportDeprecated]
            async_to_raw_response_wrapper(
                flows.create_from_document,  # pyright: ignore[reportDeprecated],
            )
        )
        self.delivery_options = (  # pyright: ignore[reportDeprecated]
            async_to_raw_response_wrapper(
                flows.delivery_options,  # pyright: ignore[reportDeprecated],
            )
        )
        self.document_schema = (  # pyright: ignore[reportDeprecated]
            async_to_raw_response_wrapper(
                flows.document_schema,  # pyright: ignore[reportDeprecated],
            )
        )
        self.dry_run = (  # pyright: ignore[reportDeprecated]
            async_to_raw_response_wrapper(
                flows.dry_run,  # pyright: ignore[reportDeprecated],
            )
        )
        self.list_repairs = (  # pyright: ignore[reportDeprecated]
            async_to_raw_response_wrapper(
                flows.list_repairs,  # pyright: ignore[reportDeprecated],
            )
        )
        self.replace_document = (  # pyright: ignore[reportDeprecated]
            async_to_raw_response_wrapper(
                flows.replace_document,  # pyright: ignore[reportDeprecated],
            )
        )
        self.retrieve_document = (  # pyright: ignore[reportDeprecated]
            async_to_raw_response_wrapper(
                flows.retrieve_document,  # pyright: ignore[reportDeprecated],
            )
        )
        self.retrieve_repair = (  # pyright: ignore[reportDeprecated]
            async_to_raw_response_wrapper(
                flows.retrieve_repair,  # pyright: ignore[reportDeprecated],
            )
        )
        self.run = (  # pyright: ignore[reportDeprecated]
            async_to_raw_response_wrapper(
                flows.run,  # pyright: ignore[reportDeprecated],
            )
        )
        self.template_context = (  # pyright: ignore[reportDeprecated]
            async_to_raw_response_wrapper(
                flows.template_context,  # pyright: ignore[reportDeprecated],
            )
        )
        self.unblock = (  # pyright: ignore[reportDeprecated]
            async_to_raw_response_wrapper(
                flows.unblock,  # pyright: ignore[reportDeprecated],
            )
        )
        self.validate = (  # pyright: ignore[reportDeprecated]
            async_to_raw_response_wrapper(
                flows.validate,  # pyright: ignore[reportDeprecated],
            )
        )
        self.validate_document = (  # pyright: ignore[reportDeprecated]
            async_to_raw_response_wrapper(
                flows.validate_document,  # pyright: ignore[reportDeprecated],
            )
        )
        self.verify = (  # pyright: ignore[reportDeprecated]
            async_to_raw_response_wrapper(
                flows.verify,  # pyright: ignore[reportDeprecated],
            )
        )

    @cached_property
    def scheduled_runs(self) -> AsyncScheduledRunsResourceWithRawResponse:
        return AsyncScheduledRunsResourceWithRawResponse(self._flows.scheduled_runs)

    @cached_property
    def actions(self) -> AsyncActionsResourceWithRawResponse:
        return AsyncActionsResourceWithRawResponse(self._flows.actions)

    @cached_property
    def state(self) -> AsyncStateResourceWithRawResponse:
        return AsyncStateResourceWithRawResponse(self._flows.state)


class FlowsResourceWithStreamingResponse:
    def __init__(self, flows: FlowsResource) -> None:
        self._flows = flows

        self.create = (  # pyright: ignore[reportDeprecated]
            to_streamed_response_wrapper(
                flows.create,  # pyright: ignore[reportDeprecated],
            )
        )
        self.retrieve = (  # pyright: ignore[reportDeprecated]
            to_streamed_response_wrapper(
                flows.retrieve,  # pyright: ignore[reportDeprecated],
            )
        )
        self.update = (  # pyright: ignore[reportDeprecated]
            to_streamed_response_wrapper(
                flows.update,  # pyright: ignore[reportDeprecated],
            )
        )
        self.list = (  # pyright: ignore[reportDeprecated]
            to_streamed_response_wrapper(
                flows.list,  # pyright: ignore[reportDeprecated],
            )
        )
        self.delete = (  # pyright: ignore[reportDeprecated]
            to_streamed_response_wrapper(
                flows.delete,  # pyright: ignore[reportDeprecated],
            )
        )
        self.activate = (  # pyright: ignore[reportDeprecated]
            to_streamed_response_wrapper(
                flows.activate,  # pyright: ignore[reportDeprecated],
            )
        )
        self.capacity = (  # pyright: ignore[reportDeprecated]
            to_streamed_response_wrapper(
                flows.capacity,  # pyright: ignore[reportDeprecated],
            )
        )
        self.clone = (  # pyright: ignore[reportDeprecated]
            to_streamed_response_wrapper(
                flows.clone,  # pyright: ignore[reportDeprecated],
            )
        )
        self.create_from_document = (  # pyright: ignore[reportDeprecated]
            to_streamed_response_wrapper(
                flows.create_from_document,  # pyright: ignore[reportDeprecated],
            )
        )
        self.delivery_options = (  # pyright: ignore[reportDeprecated]
            to_streamed_response_wrapper(
                flows.delivery_options,  # pyright: ignore[reportDeprecated],
            )
        )
        self.document_schema = (  # pyright: ignore[reportDeprecated]
            to_streamed_response_wrapper(
                flows.document_schema,  # pyright: ignore[reportDeprecated],
            )
        )
        self.dry_run = (  # pyright: ignore[reportDeprecated]
            to_streamed_response_wrapper(
                flows.dry_run,  # pyright: ignore[reportDeprecated],
            )
        )
        self.list_repairs = (  # pyright: ignore[reportDeprecated]
            to_streamed_response_wrapper(
                flows.list_repairs,  # pyright: ignore[reportDeprecated],
            )
        )
        self.replace_document = (  # pyright: ignore[reportDeprecated]
            to_streamed_response_wrapper(
                flows.replace_document,  # pyright: ignore[reportDeprecated],
            )
        )
        self.retrieve_document = (  # pyright: ignore[reportDeprecated]
            to_streamed_response_wrapper(
                flows.retrieve_document,  # pyright: ignore[reportDeprecated],
            )
        )
        self.retrieve_repair = (  # pyright: ignore[reportDeprecated]
            to_streamed_response_wrapper(
                flows.retrieve_repair,  # pyright: ignore[reportDeprecated],
            )
        )
        self.run = (  # pyright: ignore[reportDeprecated]
            to_streamed_response_wrapper(
                flows.run,  # pyright: ignore[reportDeprecated],
            )
        )
        self.template_context = (  # pyright: ignore[reportDeprecated]
            to_streamed_response_wrapper(
                flows.template_context,  # pyright: ignore[reportDeprecated],
            )
        )
        self.unblock = (  # pyright: ignore[reportDeprecated]
            to_streamed_response_wrapper(
                flows.unblock,  # pyright: ignore[reportDeprecated],
            )
        )
        self.validate = (  # pyright: ignore[reportDeprecated]
            to_streamed_response_wrapper(
                flows.validate,  # pyright: ignore[reportDeprecated],
            )
        )
        self.validate_document = (  # pyright: ignore[reportDeprecated]
            to_streamed_response_wrapper(
                flows.validate_document,  # pyright: ignore[reportDeprecated],
            )
        )
        self.verify = (  # pyright: ignore[reportDeprecated]
            to_streamed_response_wrapper(
                flows.verify,  # pyright: ignore[reportDeprecated],
            )
        )

    @cached_property
    def scheduled_runs(self) -> ScheduledRunsResourceWithStreamingResponse:
        return ScheduledRunsResourceWithStreamingResponse(self._flows.scheduled_runs)

    @cached_property
    def actions(self) -> ActionsResourceWithStreamingResponse:
        return ActionsResourceWithStreamingResponse(self._flows.actions)

    @cached_property
    def state(self) -> StateResourceWithStreamingResponse:
        return StateResourceWithStreamingResponse(self._flows.state)


class AsyncFlowsResourceWithStreamingResponse:
    def __init__(self, flows: AsyncFlowsResource) -> None:
        self._flows = flows

        self.create = (  # pyright: ignore[reportDeprecated]
            async_to_streamed_response_wrapper(
                flows.create,  # pyright: ignore[reportDeprecated],
            )
        )
        self.retrieve = (  # pyright: ignore[reportDeprecated]
            async_to_streamed_response_wrapper(
                flows.retrieve,  # pyright: ignore[reportDeprecated],
            )
        )
        self.update = (  # pyright: ignore[reportDeprecated]
            async_to_streamed_response_wrapper(
                flows.update,  # pyright: ignore[reportDeprecated],
            )
        )
        self.list = (  # pyright: ignore[reportDeprecated]
            async_to_streamed_response_wrapper(
                flows.list,  # pyright: ignore[reportDeprecated],
            )
        )
        self.delete = (  # pyright: ignore[reportDeprecated]
            async_to_streamed_response_wrapper(
                flows.delete,  # pyright: ignore[reportDeprecated],
            )
        )
        self.activate = (  # pyright: ignore[reportDeprecated]
            async_to_streamed_response_wrapper(
                flows.activate,  # pyright: ignore[reportDeprecated],
            )
        )
        self.capacity = (  # pyright: ignore[reportDeprecated]
            async_to_streamed_response_wrapper(
                flows.capacity,  # pyright: ignore[reportDeprecated],
            )
        )
        self.clone = (  # pyright: ignore[reportDeprecated]
            async_to_streamed_response_wrapper(
                flows.clone,  # pyright: ignore[reportDeprecated],
            )
        )
        self.create_from_document = (  # pyright: ignore[reportDeprecated]
            async_to_streamed_response_wrapper(
                flows.create_from_document,  # pyright: ignore[reportDeprecated],
            )
        )
        self.delivery_options = (  # pyright: ignore[reportDeprecated]
            async_to_streamed_response_wrapper(
                flows.delivery_options,  # pyright: ignore[reportDeprecated],
            )
        )
        self.document_schema = (  # pyright: ignore[reportDeprecated]
            async_to_streamed_response_wrapper(
                flows.document_schema,  # pyright: ignore[reportDeprecated],
            )
        )
        self.dry_run = (  # pyright: ignore[reportDeprecated]
            async_to_streamed_response_wrapper(
                flows.dry_run,  # pyright: ignore[reportDeprecated],
            )
        )
        self.list_repairs = (  # pyright: ignore[reportDeprecated]
            async_to_streamed_response_wrapper(
                flows.list_repairs,  # pyright: ignore[reportDeprecated],
            )
        )
        self.replace_document = (  # pyright: ignore[reportDeprecated]
            async_to_streamed_response_wrapper(
                flows.replace_document,  # pyright: ignore[reportDeprecated],
            )
        )
        self.retrieve_document = (  # pyright: ignore[reportDeprecated]
            async_to_streamed_response_wrapper(
                flows.retrieve_document,  # pyright: ignore[reportDeprecated],
            )
        )
        self.retrieve_repair = (  # pyright: ignore[reportDeprecated]
            async_to_streamed_response_wrapper(
                flows.retrieve_repair,  # pyright: ignore[reportDeprecated],
            )
        )
        self.run = (  # pyright: ignore[reportDeprecated]
            async_to_streamed_response_wrapper(
                flows.run,  # pyright: ignore[reportDeprecated],
            )
        )
        self.template_context = (  # pyright: ignore[reportDeprecated]
            async_to_streamed_response_wrapper(
                flows.template_context,  # pyright: ignore[reportDeprecated],
            )
        )
        self.unblock = (  # pyright: ignore[reportDeprecated]
            async_to_streamed_response_wrapper(
                flows.unblock,  # pyright: ignore[reportDeprecated],
            )
        )
        self.validate = (  # pyright: ignore[reportDeprecated]
            async_to_streamed_response_wrapper(
                flows.validate,  # pyright: ignore[reportDeprecated],
            )
        )
        self.validate_document = (  # pyright: ignore[reportDeprecated]
            async_to_streamed_response_wrapper(
                flows.validate_document,  # pyright: ignore[reportDeprecated],
            )
        )
        self.verify = (  # pyright: ignore[reportDeprecated]
            async_to_streamed_response_wrapper(
                flows.verify,  # pyright: ignore[reportDeprecated],
            )
        )

    @cached_property
    def scheduled_runs(self) -> AsyncScheduledRunsResourceWithStreamingResponse:
        return AsyncScheduledRunsResourceWithStreamingResponse(self._flows.scheduled_runs)

    @cached_property
    def actions(self) -> AsyncActionsResourceWithStreamingResponse:
        return AsyncActionsResourceWithStreamingResponse(self._flows.actions)

    @cached_property
    def state(self) -> AsyncStateResourceWithStreamingResponse:
        return AsyncStateResourceWithStreamingResponse(self._flows.state)
