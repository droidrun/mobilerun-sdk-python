# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, List, Union, Iterable, Optional
from typing_extensions import Literal, overload

import httpx

from .runs import (
    RunsResource,
    AsyncRunsResource,
    RunsResourceWithRawResponse,
    AsyncRunsResourceWithRawResponse,
    RunsResourceWithStreamingResponse,
    AsyncRunsResourceWithStreamingResponse,
)
from .state import (
    StateResource,
    AsyncStateResource,
    StateResourceWithRawResponse,
    AsyncStateResourceWithRawResponse,
    StateResourceWithStreamingResponse,
    AsyncStateResourceWithStreamingResponse,
)
from ...types import (
    routine_run_params,
    routine_list_params,
    routine_clone_params,
    routine_create_params,
    routine_update_params,
    routine_verify_params,
    routine_dry_run_params,
    routine_activate_params,
    routine_capacity_params,
    routine_validate_params,
    routine_template_context_params,
)
from .actions import (
    ActionsResource,
    AsyncActionsResource,
    ActionsResourceWithRawResponse,
    AsyncActionsResourceWithRawResponse,
    ActionsResourceWithStreamingResponse,
    AsyncActionsResourceWithStreamingResponse,
)
from .batches import (
    BatchesResource,
    AsyncBatchesResource,
    BatchesResourceWithRawResponse,
    AsyncBatchesResourceWithRawResponse,
    BatchesResourceWithStreamingResponse,
    AsyncBatchesResourceWithStreamingResponse,
)
from .repairs import (
    RepairsResource,
    AsyncRepairsResource,
    RepairsResourceWithRawResponse,
    AsyncRepairsResourceWithRawResponse,
    RepairsResourceWithStreamingResponse,
    AsyncRepairsResourceWithStreamingResponse,
)
from ..._types import Body, Omit, Query, Headers, NotGiven, SequenceNotStr, omit, not_given
from ..._utils import path_template, required_args, maybe_transform, async_maybe_transform
from .delivery import (
    DeliveryResource,
    AsyncDeliveryResource,
    DeliveryResourceWithRawResponse,
    AsyncDeliveryResourceWithRawResponse,
    DeliveryResourceWithStreamingResponse,
    AsyncDeliveryResourceWithStreamingResponse,
)
from .document import (
    DocumentResource,
    AsyncDocumentResource,
    DocumentResourceWithRawResponse,
    AsyncDocumentResourceWithRawResponse,
    DocumentResourceWithStreamingResponse,
    AsyncDocumentResourceWithStreamingResponse,
)
from ..._compat import cached_property
from ..._resource import SyncAPIResource, AsyncAPIResource
from ..._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ..._base_client import make_request_options
from .scheduled_runs import (
    ScheduledRunsResource,
    AsyncScheduledRunsResource,
    ScheduledRunsResourceWithRawResponse,
    AsyncScheduledRunsResourceWithRawResponse,
    ScheduledRunsResourceWithStreamingResponse,
    AsyncScheduledRunsResourceWithStreamingResponse,
)
from ...types.routine_run_response import RoutineRunResponse
from ...types.routine_list_response import RoutineListResponse
from ...types.routine_clone_response import RoutineCloneResponse
from ...types.routine_create_response import RoutineCreateResponse
from ...types.routine_delete_response import RoutineDeleteResponse
from ...types.routine_update_response import RoutineUpdateResponse
from ...types.routine_verify_response import RoutineVerifyResponse
from .batch_schedules.batch_schedules import (
    BatchSchedulesResource,
    AsyncBatchSchedulesResource,
    BatchSchedulesResourceWithRawResponse,
    AsyncBatchSchedulesResourceWithRawResponse,
    BatchSchedulesResourceWithStreamingResponse,
    AsyncBatchSchedulesResourceWithStreamingResponse,
)
from ...types.routine_dry_run_response import RoutineDryRunResponse
from ...types.routine_unblock_response import RoutineUnblockResponse
from ...types.routine_activate_response import RoutineActivateResponse
from ...types.routine_capacity_response import RoutineCapacityResponse
from ...types.routine_retrieve_response import RoutineRetrieveResponse
from ...types.routine_validate_response import RoutineValidateResponse
from ...types.routine_template_context_response import RoutineTemplateContextResponse

__all__ = ["RoutinesResource", "AsyncRoutinesResource"]


class RoutinesResource(SyncAPIResource):
    @cached_property
    def runs(self) -> RunsResource:
        return RunsResource(self._client)

    @cached_property
    def batches(self) -> BatchesResource:
        return BatchesResource(self._client)

    @cached_property
    def batch_schedules(self) -> BatchSchedulesResource:
        return BatchSchedulesResource(self._client)

    @cached_property
    def scheduled_runs(self) -> ScheduledRunsResource:
        return ScheduledRunsResource(self._client)

    @cached_property
    def state(self) -> StateResource:
        return StateResource(self._client)

    @cached_property
    def actions(self) -> ActionsResource:
        return ActionsResource(self._client)

    @cached_property
    def delivery(self) -> DeliveryResource:
        return DeliveryResource(self._client)

    @cached_property
    def repairs(self) -> RepairsResource:
        return RepairsResource(self._client)

    @cached_property
    def document(self) -> DocumentResource:
        return DocumentResource(self._client)

    @cached_property
    def with_raw_response(self) -> RoutinesResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/droidrun/mobilerun-sdk-python#accessing-raw-response-data-eg-headers
        """
        return RoutinesResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> RoutinesResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/droidrun/mobilerun-sdk-python#with_streaming_response
        """
        return RoutinesResourceWithStreamingResponse(self)

    def create(
        self,
        *,
        name: str,
        actions: Iterable[routine_create_params.Action] | Omit = omit,
        cooldown_scope: Literal["flow", "device"] | Omit = omit,
        cooldown_seconds: Optional[int] | Omit = omit,
        delivery: routine_create_params.Delivery | Omit = omit,
        description: str | Omit = omit,
        device_ids: SequenceNotStr[str] | Omit = omit,
        enabled: bool | Omit = omit,
        health_monitoring_enabled: bool | Omit = omit,
        notify_on_failure: bool | Omit = omit,
        notify_on_success: bool | Omit = omit,
        notify_webhook_id: Optional[str] | Omit = omit,
        owner_wake: Literal["final", "off"] | Omit = omit,
        recording_enabled: bool | Omit = omit,
        recording_policy: routine_create_params.RecordingPolicy | Omit = omit,
        save_sandbox_logs: bool | Omit = omit,
        self_healing_enabled: bool | Omit = omit,
        self_healing_max_attempts: int | Omit = omit,
        trigger: routine_create_params.Trigger | Omit = omit,
        trigger_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> RoutineCreateResponse:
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
            "/routines",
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
                routine_create_params.RoutineCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=RoutineCreateResponse,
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
    ) -> RoutineRetrieveResponse:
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
            path_template("/routines/{flow_id}", flow_id=flow_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=RoutineRetrieveResponse,
        )

    def update(
        self,
        flow_id: str,
        *,
        actions: Iterable[routine_update_params.Action] | Omit = omit,
        cooldown_scope: Literal["flow", "device"] | Omit = omit,
        cooldown_seconds: Optional[int] | Omit = omit,
        delivery: Optional[routine_update_params.Delivery] | Omit = omit,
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
        recording_policy: routine_update_params.RecordingPolicy | Omit = omit,
        save_sandbox_logs: bool | Omit = omit,
        self_healing_enabled: bool | Omit = omit,
        self_healing_max_attempts: int | Omit = omit,
        trigger: routine_update_params.Trigger | Omit = omit,
        trigger_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> RoutineUpdateResponse:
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
            path_template("/routines/{flow_id}", flow_id=flow_id),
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
                routine_update_params.RoutineUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=RoutineUpdateResponse,
        )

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
    ) -> RoutineListResponse:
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
            "/routines",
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
                    routine_list_params.RoutineListParams,
                ),
            ),
            cast_to=RoutineListResponse,
        )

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
    ) -> RoutineDeleteResponse:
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
            path_template("/routines/{flow_id}", flow_id=flow_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=RoutineDeleteResponse,
        )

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
    ) -> RoutineActivateResponse:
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
            path_template("/routines/{flow_id}/activate", flow_id=flow_id),
            body=maybe_transform(
                {"verification_execution_id": verification_execution_id}, routine_activate_params.RoutineActivateParams
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=RoutineActivateResponse,
        )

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
    ) -> RoutineCapacityResponse:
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
            "/routines/capacity",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform({"agent_id": agent_id}, routine_capacity_params.RoutineCapacityParams),
            ),
            cast_to=RoutineCapacityResponse,
        )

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
    ) -> RoutineCloneResponse:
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
            path_template("/routines/{flow_id}/clone", flow_id=flow_id),
            body=maybe_transform(
                {
                    "device_ids": device_ids,
                    "name": name,
                },
                routine_clone_params.RoutineCloneParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=RoutineCloneResponse,
        )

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
    ) -> RoutineDryRunResponse:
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
            path_template("/routines/{flow_id}/dry-run", flow_id=flow_id),
            body=maybe_transform({"payload": payload}, routine_dry_run_params.RoutineDryRunParams),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=RoutineDryRunResponse,
        )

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
    ) -> RoutineRunResponse:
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
            path_template("/routines/{flow_id}/run", flow_id=flow_id),
            body=maybe_transform(
                {
                    "capture_screenshots": capture_screenshots,
                    "payload": payload,
                },
                routine_run_params.RoutineRunParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=RoutineRunResponse,
        )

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
    ) -> RoutineTemplateContextResponse:
        """
        Get routine template context

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get(
            "/routines/template-context",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {"template_resolution_version": template_resolution_version},
                    routine_template_context_params.RoutineTemplateContextParams,
                ),
            ),
            cast_to=RoutineTemplateContextResponse,
        )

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
    ) -> RoutineUnblockResponse:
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
            path_template("/routines/{flow_id}/unblock", flow_id=flow_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=RoutineUnblockResponse,
        )

    @overload
    def validate(
        self,
        *,
        actions: Iterable[routine_validate_params.Variant0Action],
        name: str,
        cooldown_scope: Literal["flow", "device"] | Omit = omit,
        cooldown_seconds: Optional[int] | Omit = omit,
        delivery: routine_validate_params.Variant0Delivery | Omit = omit,
        description: str | Omit = omit,
        device_ids: SequenceNotStr[str] | Omit = omit,
        enabled: bool | Omit = omit,
        health_monitoring_enabled: bool | Omit = omit,
        notify_on_failure: bool | Omit = omit,
        notify_on_success: bool | Omit = omit,
        notify_webhook_id: Optional[str] | Omit = omit,
        owner_wake: Literal["final", "off"] | Omit = omit,
        recording_enabled: bool | Omit = omit,
        recording_policy: routine_validate_params.Variant0RecordingPolicy | Omit = omit,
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
    ) -> RoutineValidateResponse:
        """
        Validate a routine

        Args:
          owner_wake: Defaults to final.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        ...

    @overload
    def validate(
        self,
        *,
        draft: routine_validate_params.Variant1Draft,
        agent_id: str | Omit = omit,
        contract: routine_validate_params.Variant1Contract | Omit = omit,
        verify: routine_validate_params.Variant1Verify | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> RoutineValidateResponse:
        """
        Validate a routine

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        ...

    @required_args(["actions", "name"], ["draft"])
    def validate(
        self,
        *,
        actions: Iterable[routine_validate_params.Variant0Action] | Omit = omit,
        name: str | Omit = omit,
        cooldown_scope: Literal["flow", "device"] | Omit = omit,
        cooldown_seconds: Optional[int] | Omit = omit,
        delivery: routine_validate_params.Variant0Delivery | Omit = omit,
        description: str | Omit = omit,
        device_ids: SequenceNotStr[str] | Omit = omit,
        enabled: bool | Omit = omit,
        health_monitoring_enabled: bool | Omit = omit,
        notify_on_failure: bool | Omit = omit,
        notify_on_success: bool | Omit = omit,
        notify_webhook_id: Optional[str] | Omit = omit,
        owner_wake: Literal["final", "off"] | Omit = omit,
        recording_enabled: bool | Omit = omit,
        recording_policy: routine_validate_params.Variant0RecordingPolicy | Omit = omit,
        save_sandbox_logs: bool | Omit = omit,
        self_healing_enabled: bool | Omit = omit,
        self_healing_max_attempts: int | Omit = omit,
        trigger_id: str | Omit = omit,
        draft: routine_validate_params.Variant1Draft | Omit = omit,
        agent_id: str | Omit = omit,
        contract: routine_validate_params.Variant1Contract | Omit = omit,
        verify: routine_validate_params.Variant1Verify | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> RoutineValidateResponse:
        return self._post(
            "/routines/validate",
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
                routine_validate_params.RoutineValidateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=RoutineValidateResponse,
        )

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
    ) -> RoutineVerifyResponse:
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
            path_template("/routines/{flow_id}/verify", flow_id=flow_id),
            body=maybe_transform(
                {
                    "invocation_id": invocation_id,
                    "device_id": device_id,
                    "payload": payload,
                },
                routine_verify_params.RoutineVerifyParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=RoutineVerifyResponse,
        )


class AsyncRoutinesResource(AsyncAPIResource):
    @cached_property
    def runs(self) -> AsyncRunsResource:
        return AsyncRunsResource(self._client)

    @cached_property
    def batches(self) -> AsyncBatchesResource:
        return AsyncBatchesResource(self._client)

    @cached_property
    def batch_schedules(self) -> AsyncBatchSchedulesResource:
        return AsyncBatchSchedulesResource(self._client)

    @cached_property
    def scheduled_runs(self) -> AsyncScheduledRunsResource:
        return AsyncScheduledRunsResource(self._client)

    @cached_property
    def state(self) -> AsyncStateResource:
        return AsyncStateResource(self._client)

    @cached_property
    def actions(self) -> AsyncActionsResource:
        return AsyncActionsResource(self._client)

    @cached_property
    def delivery(self) -> AsyncDeliveryResource:
        return AsyncDeliveryResource(self._client)

    @cached_property
    def repairs(self) -> AsyncRepairsResource:
        return AsyncRepairsResource(self._client)

    @cached_property
    def document(self) -> AsyncDocumentResource:
        return AsyncDocumentResource(self._client)

    @cached_property
    def with_raw_response(self) -> AsyncRoutinesResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/droidrun/mobilerun-sdk-python#accessing-raw-response-data-eg-headers
        """
        return AsyncRoutinesResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncRoutinesResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/droidrun/mobilerun-sdk-python#with_streaming_response
        """
        return AsyncRoutinesResourceWithStreamingResponse(self)

    async def create(
        self,
        *,
        name: str,
        actions: Iterable[routine_create_params.Action] | Omit = omit,
        cooldown_scope: Literal["flow", "device"] | Omit = omit,
        cooldown_seconds: Optional[int] | Omit = omit,
        delivery: routine_create_params.Delivery | Omit = omit,
        description: str | Omit = omit,
        device_ids: SequenceNotStr[str] | Omit = omit,
        enabled: bool | Omit = omit,
        health_monitoring_enabled: bool | Omit = omit,
        notify_on_failure: bool | Omit = omit,
        notify_on_success: bool | Omit = omit,
        notify_webhook_id: Optional[str] | Omit = omit,
        owner_wake: Literal["final", "off"] | Omit = omit,
        recording_enabled: bool | Omit = omit,
        recording_policy: routine_create_params.RecordingPolicy | Omit = omit,
        save_sandbox_logs: bool | Omit = omit,
        self_healing_enabled: bool | Omit = omit,
        self_healing_max_attempts: int | Omit = omit,
        trigger: routine_create_params.Trigger | Omit = omit,
        trigger_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> RoutineCreateResponse:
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
            "/routines",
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
                routine_create_params.RoutineCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=RoutineCreateResponse,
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
    ) -> RoutineRetrieveResponse:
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
            path_template("/routines/{flow_id}", flow_id=flow_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=RoutineRetrieveResponse,
        )

    async def update(
        self,
        flow_id: str,
        *,
        actions: Iterable[routine_update_params.Action] | Omit = omit,
        cooldown_scope: Literal["flow", "device"] | Omit = omit,
        cooldown_seconds: Optional[int] | Omit = omit,
        delivery: Optional[routine_update_params.Delivery] | Omit = omit,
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
        recording_policy: routine_update_params.RecordingPolicy | Omit = omit,
        save_sandbox_logs: bool | Omit = omit,
        self_healing_enabled: bool | Omit = omit,
        self_healing_max_attempts: int | Omit = omit,
        trigger: routine_update_params.Trigger | Omit = omit,
        trigger_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> RoutineUpdateResponse:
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
            path_template("/routines/{flow_id}", flow_id=flow_id),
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
                routine_update_params.RoutineUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=RoutineUpdateResponse,
        )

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
    ) -> RoutineListResponse:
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
            "/routines",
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
                    routine_list_params.RoutineListParams,
                ),
            ),
            cast_to=RoutineListResponse,
        )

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
    ) -> RoutineDeleteResponse:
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
            path_template("/routines/{flow_id}", flow_id=flow_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=RoutineDeleteResponse,
        )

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
    ) -> RoutineActivateResponse:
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
            path_template("/routines/{flow_id}/activate", flow_id=flow_id),
            body=await async_maybe_transform(
                {"verification_execution_id": verification_execution_id}, routine_activate_params.RoutineActivateParams
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=RoutineActivateResponse,
        )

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
    ) -> RoutineCapacityResponse:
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
            "/routines/capacity",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {"agent_id": agent_id}, routine_capacity_params.RoutineCapacityParams
                ),
            ),
            cast_to=RoutineCapacityResponse,
        )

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
    ) -> RoutineCloneResponse:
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
            path_template("/routines/{flow_id}/clone", flow_id=flow_id),
            body=await async_maybe_transform(
                {
                    "device_ids": device_ids,
                    "name": name,
                },
                routine_clone_params.RoutineCloneParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=RoutineCloneResponse,
        )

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
    ) -> RoutineDryRunResponse:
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
            path_template("/routines/{flow_id}/dry-run", flow_id=flow_id),
            body=await async_maybe_transform({"payload": payload}, routine_dry_run_params.RoutineDryRunParams),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=RoutineDryRunResponse,
        )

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
    ) -> RoutineRunResponse:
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
            path_template("/routines/{flow_id}/run", flow_id=flow_id),
            body=await async_maybe_transform(
                {
                    "capture_screenshots": capture_screenshots,
                    "payload": payload,
                },
                routine_run_params.RoutineRunParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=RoutineRunResponse,
        )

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
    ) -> RoutineTemplateContextResponse:
        """
        Get routine template context

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._get(
            "/routines/template-context",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {"template_resolution_version": template_resolution_version},
                    routine_template_context_params.RoutineTemplateContextParams,
                ),
            ),
            cast_to=RoutineTemplateContextResponse,
        )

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
    ) -> RoutineUnblockResponse:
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
            path_template("/routines/{flow_id}/unblock", flow_id=flow_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=RoutineUnblockResponse,
        )

    @overload
    async def validate(
        self,
        *,
        actions: Iterable[routine_validate_params.Variant0Action],
        name: str,
        cooldown_scope: Literal["flow", "device"] | Omit = omit,
        cooldown_seconds: Optional[int] | Omit = omit,
        delivery: routine_validate_params.Variant0Delivery | Omit = omit,
        description: str | Omit = omit,
        device_ids: SequenceNotStr[str] | Omit = omit,
        enabled: bool | Omit = omit,
        health_monitoring_enabled: bool | Omit = omit,
        notify_on_failure: bool | Omit = omit,
        notify_on_success: bool | Omit = omit,
        notify_webhook_id: Optional[str] | Omit = omit,
        owner_wake: Literal["final", "off"] | Omit = omit,
        recording_enabled: bool | Omit = omit,
        recording_policy: routine_validate_params.Variant0RecordingPolicy | Omit = omit,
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
    ) -> RoutineValidateResponse:
        """
        Validate a routine

        Args:
          owner_wake: Defaults to final.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        ...

    @overload
    async def validate(
        self,
        *,
        draft: routine_validate_params.Variant1Draft,
        agent_id: str | Omit = omit,
        contract: routine_validate_params.Variant1Contract | Omit = omit,
        verify: routine_validate_params.Variant1Verify | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> RoutineValidateResponse:
        """
        Validate a routine

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        ...

    @required_args(["actions", "name"], ["draft"])
    async def validate(
        self,
        *,
        actions: Iterable[routine_validate_params.Variant0Action] | Omit = omit,
        name: str | Omit = omit,
        cooldown_scope: Literal["flow", "device"] | Omit = omit,
        cooldown_seconds: Optional[int] | Omit = omit,
        delivery: routine_validate_params.Variant0Delivery | Omit = omit,
        description: str | Omit = omit,
        device_ids: SequenceNotStr[str] | Omit = omit,
        enabled: bool | Omit = omit,
        health_monitoring_enabled: bool | Omit = omit,
        notify_on_failure: bool | Omit = omit,
        notify_on_success: bool | Omit = omit,
        notify_webhook_id: Optional[str] | Omit = omit,
        owner_wake: Literal["final", "off"] | Omit = omit,
        recording_enabled: bool | Omit = omit,
        recording_policy: routine_validate_params.Variant0RecordingPolicy | Omit = omit,
        save_sandbox_logs: bool | Omit = omit,
        self_healing_enabled: bool | Omit = omit,
        self_healing_max_attempts: int | Omit = omit,
        trigger_id: str | Omit = omit,
        draft: routine_validate_params.Variant1Draft | Omit = omit,
        agent_id: str | Omit = omit,
        contract: routine_validate_params.Variant1Contract | Omit = omit,
        verify: routine_validate_params.Variant1Verify | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> RoutineValidateResponse:
        return await self._post(
            "/routines/validate",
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
                routine_validate_params.RoutineValidateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=RoutineValidateResponse,
        )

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
    ) -> RoutineVerifyResponse:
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
            path_template("/routines/{flow_id}/verify", flow_id=flow_id),
            body=await async_maybe_transform(
                {
                    "invocation_id": invocation_id,
                    "device_id": device_id,
                    "payload": payload,
                },
                routine_verify_params.RoutineVerifyParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=RoutineVerifyResponse,
        )


class RoutinesResourceWithRawResponse:
    def __init__(self, routines: RoutinesResource) -> None:
        self._routines = routines

        self.create = to_raw_response_wrapper(
            routines.create,
        )
        self.retrieve = to_raw_response_wrapper(
            routines.retrieve,
        )
        self.update = to_raw_response_wrapper(
            routines.update,
        )
        self.list = to_raw_response_wrapper(
            routines.list,
        )
        self.delete = to_raw_response_wrapper(
            routines.delete,
        )
        self.activate = to_raw_response_wrapper(
            routines.activate,
        )
        self.capacity = to_raw_response_wrapper(
            routines.capacity,
        )
        self.clone = to_raw_response_wrapper(
            routines.clone,
        )
        self.dry_run = to_raw_response_wrapper(
            routines.dry_run,
        )
        self.run = to_raw_response_wrapper(
            routines.run,
        )
        self.template_context = to_raw_response_wrapper(
            routines.template_context,
        )
        self.unblock = to_raw_response_wrapper(
            routines.unblock,
        )
        self.validate = to_raw_response_wrapper(
            routines.validate,
        )
        self.verify = to_raw_response_wrapper(
            routines.verify,
        )

    @cached_property
    def runs(self) -> RunsResourceWithRawResponse:
        return RunsResourceWithRawResponse(self._routines.runs)

    @cached_property
    def batches(self) -> BatchesResourceWithRawResponse:
        return BatchesResourceWithRawResponse(self._routines.batches)

    @cached_property
    def batch_schedules(self) -> BatchSchedulesResourceWithRawResponse:
        return BatchSchedulesResourceWithRawResponse(self._routines.batch_schedules)

    @cached_property
    def scheduled_runs(self) -> ScheduledRunsResourceWithRawResponse:
        return ScheduledRunsResourceWithRawResponse(self._routines.scheduled_runs)

    @cached_property
    def state(self) -> StateResourceWithRawResponse:
        return StateResourceWithRawResponse(self._routines.state)

    @cached_property
    def actions(self) -> ActionsResourceWithRawResponse:
        return ActionsResourceWithRawResponse(self._routines.actions)

    @cached_property
    def delivery(self) -> DeliveryResourceWithRawResponse:
        return DeliveryResourceWithRawResponse(self._routines.delivery)

    @cached_property
    def repairs(self) -> RepairsResourceWithRawResponse:
        return RepairsResourceWithRawResponse(self._routines.repairs)

    @cached_property
    def document(self) -> DocumentResourceWithRawResponse:
        return DocumentResourceWithRawResponse(self._routines.document)


class AsyncRoutinesResourceWithRawResponse:
    def __init__(self, routines: AsyncRoutinesResource) -> None:
        self._routines = routines

        self.create = async_to_raw_response_wrapper(
            routines.create,
        )
        self.retrieve = async_to_raw_response_wrapper(
            routines.retrieve,
        )
        self.update = async_to_raw_response_wrapper(
            routines.update,
        )
        self.list = async_to_raw_response_wrapper(
            routines.list,
        )
        self.delete = async_to_raw_response_wrapper(
            routines.delete,
        )
        self.activate = async_to_raw_response_wrapper(
            routines.activate,
        )
        self.capacity = async_to_raw_response_wrapper(
            routines.capacity,
        )
        self.clone = async_to_raw_response_wrapper(
            routines.clone,
        )
        self.dry_run = async_to_raw_response_wrapper(
            routines.dry_run,
        )
        self.run = async_to_raw_response_wrapper(
            routines.run,
        )
        self.template_context = async_to_raw_response_wrapper(
            routines.template_context,
        )
        self.unblock = async_to_raw_response_wrapper(
            routines.unblock,
        )
        self.validate = async_to_raw_response_wrapper(
            routines.validate,
        )
        self.verify = async_to_raw_response_wrapper(
            routines.verify,
        )

    @cached_property
    def runs(self) -> AsyncRunsResourceWithRawResponse:
        return AsyncRunsResourceWithRawResponse(self._routines.runs)

    @cached_property
    def batches(self) -> AsyncBatchesResourceWithRawResponse:
        return AsyncBatchesResourceWithRawResponse(self._routines.batches)

    @cached_property
    def batch_schedules(self) -> AsyncBatchSchedulesResourceWithRawResponse:
        return AsyncBatchSchedulesResourceWithRawResponse(self._routines.batch_schedules)

    @cached_property
    def scheduled_runs(self) -> AsyncScheduledRunsResourceWithRawResponse:
        return AsyncScheduledRunsResourceWithRawResponse(self._routines.scheduled_runs)

    @cached_property
    def state(self) -> AsyncStateResourceWithRawResponse:
        return AsyncStateResourceWithRawResponse(self._routines.state)

    @cached_property
    def actions(self) -> AsyncActionsResourceWithRawResponse:
        return AsyncActionsResourceWithRawResponse(self._routines.actions)

    @cached_property
    def delivery(self) -> AsyncDeliveryResourceWithRawResponse:
        return AsyncDeliveryResourceWithRawResponse(self._routines.delivery)

    @cached_property
    def repairs(self) -> AsyncRepairsResourceWithRawResponse:
        return AsyncRepairsResourceWithRawResponse(self._routines.repairs)

    @cached_property
    def document(self) -> AsyncDocumentResourceWithRawResponse:
        return AsyncDocumentResourceWithRawResponse(self._routines.document)


class RoutinesResourceWithStreamingResponse:
    def __init__(self, routines: RoutinesResource) -> None:
        self._routines = routines

        self.create = to_streamed_response_wrapper(
            routines.create,
        )
        self.retrieve = to_streamed_response_wrapper(
            routines.retrieve,
        )
        self.update = to_streamed_response_wrapper(
            routines.update,
        )
        self.list = to_streamed_response_wrapper(
            routines.list,
        )
        self.delete = to_streamed_response_wrapper(
            routines.delete,
        )
        self.activate = to_streamed_response_wrapper(
            routines.activate,
        )
        self.capacity = to_streamed_response_wrapper(
            routines.capacity,
        )
        self.clone = to_streamed_response_wrapper(
            routines.clone,
        )
        self.dry_run = to_streamed_response_wrapper(
            routines.dry_run,
        )
        self.run = to_streamed_response_wrapper(
            routines.run,
        )
        self.template_context = to_streamed_response_wrapper(
            routines.template_context,
        )
        self.unblock = to_streamed_response_wrapper(
            routines.unblock,
        )
        self.validate = to_streamed_response_wrapper(
            routines.validate,
        )
        self.verify = to_streamed_response_wrapper(
            routines.verify,
        )

    @cached_property
    def runs(self) -> RunsResourceWithStreamingResponse:
        return RunsResourceWithStreamingResponse(self._routines.runs)

    @cached_property
    def batches(self) -> BatchesResourceWithStreamingResponse:
        return BatchesResourceWithStreamingResponse(self._routines.batches)

    @cached_property
    def batch_schedules(self) -> BatchSchedulesResourceWithStreamingResponse:
        return BatchSchedulesResourceWithStreamingResponse(self._routines.batch_schedules)

    @cached_property
    def scheduled_runs(self) -> ScheduledRunsResourceWithStreamingResponse:
        return ScheduledRunsResourceWithStreamingResponse(self._routines.scheduled_runs)

    @cached_property
    def state(self) -> StateResourceWithStreamingResponse:
        return StateResourceWithStreamingResponse(self._routines.state)

    @cached_property
    def actions(self) -> ActionsResourceWithStreamingResponse:
        return ActionsResourceWithStreamingResponse(self._routines.actions)

    @cached_property
    def delivery(self) -> DeliveryResourceWithStreamingResponse:
        return DeliveryResourceWithStreamingResponse(self._routines.delivery)

    @cached_property
    def repairs(self) -> RepairsResourceWithStreamingResponse:
        return RepairsResourceWithStreamingResponse(self._routines.repairs)

    @cached_property
    def document(self) -> DocumentResourceWithStreamingResponse:
        return DocumentResourceWithStreamingResponse(self._routines.document)


class AsyncRoutinesResourceWithStreamingResponse:
    def __init__(self, routines: AsyncRoutinesResource) -> None:
        self._routines = routines

        self.create = async_to_streamed_response_wrapper(
            routines.create,
        )
        self.retrieve = async_to_streamed_response_wrapper(
            routines.retrieve,
        )
        self.update = async_to_streamed_response_wrapper(
            routines.update,
        )
        self.list = async_to_streamed_response_wrapper(
            routines.list,
        )
        self.delete = async_to_streamed_response_wrapper(
            routines.delete,
        )
        self.activate = async_to_streamed_response_wrapper(
            routines.activate,
        )
        self.capacity = async_to_streamed_response_wrapper(
            routines.capacity,
        )
        self.clone = async_to_streamed_response_wrapper(
            routines.clone,
        )
        self.dry_run = async_to_streamed_response_wrapper(
            routines.dry_run,
        )
        self.run = async_to_streamed_response_wrapper(
            routines.run,
        )
        self.template_context = async_to_streamed_response_wrapper(
            routines.template_context,
        )
        self.unblock = async_to_streamed_response_wrapper(
            routines.unblock,
        )
        self.validate = async_to_streamed_response_wrapper(
            routines.validate,
        )
        self.verify = async_to_streamed_response_wrapper(
            routines.verify,
        )

    @cached_property
    def runs(self) -> AsyncRunsResourceWithStreamingResponse:
        return AsyncRunsResourceWithStreamingResponse(self._routines.runs)

    @cached_property
    def batches(self) -> AsyncBatchesResourceWithStreamingResponse:
        return AsyncBatchesResourceWithStreamingResponse(self._routines.batches)

    @cached_property
    def batch_schedules(self) -> AsyncBatchSchedulesResourceWithStreamingResponse:
        return AsyncBatchSchedulesResourceWithStreamingResponse(self._routines.batch_schedules)

    @cached_property
    def scheduled_runs(self) -> AsyncScheduledRunsResourceWithStreamingResponse:
        return AsyncScheduledRunsResourceWithStreamingResponse(self._routines.scheduled_runs)

    @cached_property
    def state(self) -> AsyncStateResourceWithStreamingResponse:
        return AsyncStateResourceWithStreamingResponse(self._routines.state)

    @cached_property
    def actions(self) -> AsyncActionsResourceWithStreamingResponse:
        return AsyncActionsResourceWithStreamingResponse(self._routines.actions)

    @cached_property
    def delivery(self) -> AsyncDeliveryResourceWithStreamingResponse:
        return AsyncDeliveryResourceWithStreamingResponse(self._routines.delivery)

    @cached_property
    def repairs(self) -> AsyncRepairsResourceWithStreamingResponse:
        return AsyncRepairsResourceWithStreamingResponse(self._routines.repairs)

    @cached_property
    def document(self) -> AsyncDocumentResourceWithStreamingResponse:
        return AsyncDocumentResourceWithStreamingResponse(self._routines.document)
