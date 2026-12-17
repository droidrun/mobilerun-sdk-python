# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from tests.utils import assert_matches_type
from mobilerun_sdk import Mobilerun, AsyncMobilerun
from mobilerun_sdk.types.workflows import (
    FlowRunResponse,
    FlowListResponse,
    FlowCloneResponse,
    FlowCreateResponse,
    FlowDeleteResponse,
    FlowDryRunResponse,
    FlowUpdateResponse,
    FlowVerifyResponse,
    FlowUnblockResponse,
    FlowActivateResponse,
    FlowCapacityResponse,
    FlowRetrieveResponse,
    FlowValidateResponse,
    FlowListRepairsResponse,
    FlowDocumentSchemaResponse,
    FlowRetrieveRepairResponse,
    FlowDeliveryOptionsResponse,
    FlowReplaceDocumentResponse,
    FlowTemplateContextResponse,
    FlowRetrieveDocumentResponse,
    FlowValidateDocumentResponse,
    FlowCreateFromDocumentResponse,
)

# pyright: reportDeprecated=false

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestFlows:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create(self, client: Mobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            flow = client.workflows.flows.create(
                name="Daily report",
            )

        assert_matches_type(FlowCreateResponse, flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create_with_all_params(self, client: Mobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            flow = client.workflows.flows.create(
                name="Daily report",
                actions=[
                    {
                        "action_id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                        "position": 0,
                        "children": [
                            {
                                "action_id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                                "position": 0,
                                "continue_on_error": True,
                                "key": "key",
                                "name_override": "x",
                                "overrides": {"params": {"foo": "bar"}},
                                "recording_enabled": True,
                            }
                        ],
                        "continue_on_error": True,
                        "key": "key",
                        "name_override": "x",
                        "overrides": {"params": {"foo": "bar"}},
                        "recording_enabled": True,
                    }
                ],
                cooldown_scope="flow",
                cooldown_seconds=0,
                delivery={
                    "destination": "mobilerun",
                    "folder": "x",
                    "recording": {"filename": "x"},
                    "screenshots": {},
                },
                description="description",
                device_ids=["182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e"],
                enabled=True,
                health_monitoring_enabled=True,
                notify_on_failure=True,
                notify_on_success=True,
                notify_webhook_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                owner_wake="final",
                recording_enabled=True,
                recording_policy={"mode": "off"},
                save_sandbox_logs=True,
                self_healing_enabled=True,
                self_healing_max_attempts=1,
                trigger={
                    "activation": "event",
                    "name": "x",
                    "conditions": {
                        "all": [{}],
                        "any": [{}],
                    },
                    "custom_payload_schema": {"foo": "bar"},
                    "description": "description",
                    "event_type": "eventType",
                    "payload": {"foo": "bar"},
                    "schedule_rule": {
                        "type": "once",
                        "date_time": "dateTime",
                        "expression": "expression",
                        "jitter": {
                            "after_minutes": 0,
                            "before_minutes": 0,
                        },
                        "rrule": "rrule",
                    },
                    "timezone": "timezone",
                },
                trigger_id="3f2b8c4e-5a1d-4e6f-9b7a-2c1d0e9f8a7b",
            )

        assert_matches_type(FlowCreateResponse, flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_create(self, client: Mobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            response = client.workflows.flows.with_raw_response.create(
                name="Daily report",
            )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        flow = response.parse()
        assert_matches_type(FlowCreateResponse, flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_create(self, client: Mobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            with client.workflows.flows.with_streaming_response.create(
                name="Daily report",
            ) as response:
                assert not response.is_closed
                assert response.http_request.headers.get("X-Stainless-Lang") == "python"

                flow = response.parse()
                assert_matches_type(FlowCreateResponse, flow, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_retrieve(self, client: Mobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            flow = client.workflows.flows.retrieve(
                "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            )

        assert_matches_type(FlowRetrieveResponse, flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_retrieve(self, client: Mobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            response = client.workflows.flows.with_raw_response.retrieve(
                "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        flow = response.parse()
        assert_matches_type(FlowRetrieveResponse, flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_retrieve(self, client: Mobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            with client.workflows.flows.with_streaming_response.retrieve(
                "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            ) as response:
                assert not response.is_closed
                assert response.http_request.headers.get("X-Stainless-Lang") == "python"

                flow = response.parse()
                assert_matches_type(FlowRetrieveResponse, flow, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_retrieve(self, client: Mobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            with pytest.raises(ValueError, match=r"Expected a non-empty value for `flow_id` but received ''"):
                client.workflows.flows.with_raw_response.retrieve(
                    "",
                )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_update(self, client: Mobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            flow = client.workflows.flows.update(
                flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            )

        assert_matches_type(FlowUpdateResponse, flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_update_with_all_params(self, client: Mobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            flow = client.workflows.flows.update(
                flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                actions=[
                    {
                        "action_id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                        "position": 0,
                        "children": [
                            {
                                "action_id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                                "position": 0,
                                "continue_on_error": True,
                                "key": "key",
                                "name_override": "x",
                                "overrides": {"params": {"foo": "bar"}},
                                "recording_enabled": True,
                            }
                        ],
                        "continue_on_error": True,
                        "key": "key",
                        "name_override": "x",
                        "overrides": {"params": {"foo": "bar"}},
                        "recording_enabled": True,
                    }
                ],
                cooldown_scope="flow",
                cooldown_seconds=0,
                delivery={
                    "destination": "mobilerun",
                    "folder": "x",
                    "recording": {"filename": "x"},
                    "screenshots": {},
                },
                description="description",
                device_ids=["182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e"],
                enabled=True,
                health_monitoring_enabled=True,
                lifecycle_status="enabled",
                name="x",
                notify_on_failure=True,
                notify_on_success=True,
                notify_webhook_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                owner_wake="final",
                recording_enabled=True,
                recording_policy={"mode": "off"},
                save_sandbox_logs=True,
                self_healing_enabled=True,
                self_healing_max_attempts=1,
                trigger={
                    "activation": "event",
                    "conditions": {
                        "all": [{}],
                        "any": [{}],
                    },
                    "custom_payload_schema": {"foo": "bar"},
                    "description": "description",
                    "event_type": "eventType",
                    "name": "x",
                    "payload": {"foo": "bar"},
                    "schedule_rule": {
                        "type": "once",
                        "date_time": "dateTime",
                        "expression": "expression",
                        "jitter": {
                            "after_minutes": 0,
                            "before_minutes": 0,
                        },
                        "rrule": "rrule",
                    },
                    "timezone": "timezone",
                },
                trigger_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            )

        assert_matches_type(FlowUpdateResponse, flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_update(self, client: Mobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            response = client.workflows.flows.with_raw_response.update(
                flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        flow = response.parse()
        assert_matches_type(FlowUpdateResponse, flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_update(self, client: Mobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            with client.workflows.flows.with_streaming_response.update(
                flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            ) as response:
                assert not response.is_closed
                assert response.http_request.headers.get("X-Stainless-Lang") == "python"

                flow = response.parse()
                assert_matches_type(FlowUpdateResponse, flow, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_update(self, client: Mobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            with pytest.raises(ValueError, match=r"Expected a non-empty value for `flow_id` but received ''"):
                client.workflows.flows.with_raw_response.update(
                    flow_id="",
                )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list(self, client: Mobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            flow = client.workflows.flows.list()

        assert_matches_type(FlowListResponse, flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list_with_all_params(self, client: Mobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            flow = client.workflows.flows.list(
                agent_id=["unassigned"],
                created_by="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                enabled="true",
                mine="true",
                order_by="name",
                order_by_direction="asc",
                page=1,
                page_size=1,
                search="x",
                status=["healthy"],
                trigger_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            )

        assert_matches_type(FlowListResponse, flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_list(self, client: Mobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            response = client.workflows.flows.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        flow = response.parse()
        assert_matches_type(FlowListResponse, flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_list(self, client: Mobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            with client.workflows.flows.with_streaming_response.list() as response:
                assert not response.is_closed
                assert response.http_request.headers.get("X-Stainless-Lang") == "python"

                flow = response.parse()
                assert_matches_type(FlowListResponse, flow, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_delete(self, client: Mobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            flow = client.workflows.flows.delete(
                "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            )

        assert_matches_type(FlowDeleteResponse, flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_delete(self, client: Mobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            response = client.workflows.flows.with_raw_response.delete(
                "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        flow = response.parse()
        assert_matches_type(FlowDeleteResponse, flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_delete(self, client: Mobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            with client.workflows.flows.with_streaming_response.delete(
                "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            ) as response:
                assert not response.is_closed
                assert response.http_request.headers.get("X-Stainless-Lang") == "python"

                flow = response.parse()
                assert_matches_type(FlowDeleteResponse, flow, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_delete(self, client: Mobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            with pytest.raises(ValueError, match=r"Expected a non-empty value for `flow_id` but received ''"):
                client.workflows.flows.with_raw_response.delete(
                    "",
                )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_activate(self, client: Mobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            flow = client.workflows.flows.activate(
                flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                verification_execution_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            )

        assert_matches_type(FlowActivateResponse, flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_activate(self, client: Mobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            response = client.workflows.flows.with_raw_response.activate(
                flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                verification_execution_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        flow = response.parse()
        assert_matches_type(FlowActivateResponse, flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_activate(self, client: Mobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            with client.workflows.flows.with_streaming_response.activate(
                flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                verification_execution_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            ) as response:
                assert not response.is_closed
                assert response.http_request.headers.get("X-Stainless-Lang") == "python"

                flow = response.parse()
                assert_matches_type(FlowActivateResponse, flow, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_activate(self, client: Mobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            with pytest.raises(ValueError, match=r"Expected a non-empty value for `flow_id` but received ''"):
                client.workflows.flows.with_raw_response.activate(
                    flow_id="",
                    verification_execution_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_capacity(self, client: Mobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            flow = client.workflows.flows.capacity()

        assert_matches_type(FlowCapacityResponse, flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_capacity_with_all_params(self, client: Mobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            flow = client.workflows.flows.capacity(
                agent_id="unassigned",
            )

        assert_matches_type(FlowCapacityResponse, flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_capacity(self, client: Mobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            response = client.workflows.flows.with_raw_response.capacity()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        flow = response.parse()
        assert_matches_type(FlowCapacityResponse, flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_capacity(self, client: Mobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            with client.workflows.flows.with_streaming_response.capacity() as response:
                assert not response.is_closed
                assert response.http_request.headers.get("X-Stainless-Lang") == "python"

                flow = response.parse()
                assert_matches_type(FlowCapacityResponse, flow, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_clone(self, client: Mobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            flow = client.workflows.flows.clone(
                flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            )

        assert_matches_type(FlowCloneResponse, flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_clone_with_all_params(self, client: Mobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            flow = client.workflows.flows.clone(
                flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                device_ids=["182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e"],
                name="x",
            )

        assert_matches_type(FlowCloneResponse, flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_clone(self, client: Mobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            response = client.workflows.flows.with_raw_response.clone(
                flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        flow = response.parse()
        assert_matches_type(FlowCloneResponse, flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_clone(self, client: Mobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            with client.workflows.flows.with_streaming_response.clone(
                flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            ) as response:
                assert not response.is_closed
                assert response.http_request.headers.get("X-Stainless-Lang") == "python"

                flow = response.parse()
                assert_matches_type(FlowCloneResponse, flow, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_clone(self, client: Mobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            with pytest.raises(ValueError, match=r"Expected a non-empty value for `flow_id` but received ''"):
                client.workflows.flows.with_raw_response.clone(
                    flow_id="",
                )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create_from_document(self, client: Mobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            flow = client.workflows.flows.create_from_document(
                document={
                    "$schema": "https://api.mobilerun.ai/v1/flows/document-schema",
                    "name": "Save a note as a file",
                    "on": {
                        "custom": {
                            "inputs": {
                                "properties": {"text": {"type": "string"}},
                                "required": ["text"],
                                "type": "object",
                            }
                        }
                    },
                    "steps": [
                        {
                            "id": "save",
                            "uses": "files.upload",
                            "with": {
                                "content": "{{event.payload.text}}",
                                "filename": "note.txt",
                                "mimeType": "text/plain",
                            },
                        },
                        {
                            "id": "notify",
                            "uses": "webhooks.send",
                            "with": {
                                "data": {"fileId": "{{steps.save.body.fileId}}"},
                                "endpointId": "00000000-0000-0000-0000-000000000000",
                            },
                        },
                    ],
                    "version": 1,
                },
            )

        assert_matches_type(FlowCreateFromDocumentResponse, flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_create_from_document(self, client: Mobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            response = client.workflows.flows.with_raw_response.create_from_document(
                document={
                    "$schema": "https://api.mobilerun.ai/v1/flows/document-schema",
                    "name": "Save a note as a file",
                    "on": {
                        "custom": {
                            "inputs": {
                                "properties": {"text": {"type": "string"}},
                                "required": ["text"],
                                "type": "object",
                            }
                        }
                    },
                    "steps": [
                        {
                            "id": "save",
                            "uses": "files.upload",
                            "with": {
                                "content": "{{event.payload.text}}",
                                "filename": "note.txt",
                                "mimeType": "text/plain",
                            },
                        },
                        {
                            "id": "notify",
                            "uses": "webhooks.send",
                            "with": {
                                "data": {"fileId": "{{steps.save.body.fileId}}"},
                                "endpointId": "00000000-0000-0000-0000-000000000000",
                            },
                        },
                    ],
                    "version": 1,
                },
            )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        flow = response.parse()
        assert_matches_type(FlowCreateFromDocumentResponse, flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_create_from_document(self, client: Mobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            with client.workflows.flows.with_streaming_response.create_from_document(
                document={
                    "$schema": "https://api.mobilerun.ai/v1/flows/document-schema",
                    "name": "Save a note as a file",
                    "on": {
                        "custom": {
                            "inputs": {
                                "properties": {"text": {"type": "string"}},
                                "required": ["text"],
                                "type": "object",
                            }
                        }
                    },
                    "steps": [
                        {
                            "id": "save",
                            "uses": "files.upload",
                            "with": {
                                "content": "{{event.payload.text}}",
                                "filename": "note.txt",
                                "mimeType": "text/plain",
                            },
                        },
                        {
                            "id": "notify",
                            "uses": "webhooks.send",
                            "with": {
                                "data": {"fileId": "{{steps.save.body.fileId}}"},
                                "endpointId": "00000000-0000-0000-0000-000000000000",
                            },
                        },
                    ],
                    "version": 1,
                },
            ) as response:
                assert not response.is_closed
                assert response.http_request.headers.get("X-Stainless-Lang") == "python"

                flow = response.parse()
                assert_matches_type(FlowCreateFromDocumentResponse, flow, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_delivery_options(self, client: Mobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            flow = client.workflows.flows.delivery_options(
                "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            )

        assert_matches_type(FlowDeliveryOptionsResponse, flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_delivery_options(self, client: Mobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            response = client.workflows.flows.with_raw_response.delivery_options(
                "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        flow = response.parse()
        assert_matches_type(FlowDeliveryOptionsResponse, flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_delivery_options(self, client: Mobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            with client.workflows.flows.with_streaming_response.delivery_options(
                "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            ) as response:
                assert not response.is_closed
                assert response.http_request.headers.get("X-Stainless-Lang") == "python"

                flow = response.parse()
                assert_matches_type(FlowDeliveryOptionsResponse, flow, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_delivery_options(self, client: Mobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            with pytest.raises(ValueError, match=r"Expected a non-empty value for `flow_id` but received ''"):
                client.workflows.flows.with_raw_response.delivery_options(
                    "",
                )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_document_schema(self, client: Mobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            flow = client.workflows.flows.document_schema()

        assert_matches_type(FlowDocumentSchemaResponse, flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_document_schema_with_all_params(self, client: Mobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            flow = client.workflows.flows.document_schema(
                profile="agent_routine",
            )

        assert_matches_type(FlowDocumentSchemaResponse, flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_document_schema(self, client: Mobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            response = client.workflows.flows.with_raw_response.document_schema()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        flow = response.parse()
        assert_matches_type(FlowDocumentSchemaResponse, flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_document_schema(self, client: Mobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            with client.workflows.flows.with_streaming_response.document_schema() as response:
                assert not response.is_closed
                assert response.http_request.headers.get("X-Stainless-Lang") == "python"

                flow = response.parse()
                assert_matches_type(FlowDocumentSchemaResponse, flow, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_dry_run(self, client: Mobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            flow = client.workflows.flows.dry_run(
                flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            )

        assert_matches_type(FlowDryRunResponse, flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_dry_run_with_all_params(self, client: Mobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            flow = client.workflows.flows.dry_run(
                flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                payload={"foo": "bar"},
            )

        assert_matches_type(FlowDryRunResponse, flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_dry_run(self, client: Mobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            response = client.workflows.flows.with_raw_response.dry_run(
                flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        flow = response.parse()
        assert_matches_type(FlowDryRunResponse, flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_dry_run(self, client: Mobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            with client.workflows.flows.with_streaming_response.dry_run(
                flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            ) as response:
                assert not response.is_closed
                assert response.http_request.headers.get("X-Stainless-Lang") == "python"

                flow = response.parse()
                assert_matches_type(FlowDryRunResponse, flow, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_dry_run(self, client: Mobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            with pytest.raises(ValueError, match=r"Expected a non-empty value for `flow_id` but received ''"):
                client.workflows.flows.with_raw_response.dry_run(
                    flow_id="",
                )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list_repairs(self, client: Mobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            flow = client.workflows.flows.list_repairs(
                "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            )

        assert_matches_type(FlowListRepairsResponse, flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_list_repairs(self, client: Mobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            response = client.workflows.flows.with_raw_response.list_repairs(
                "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        flow = response.parse()
        assert_matches_type(FlowListRepairsResponse, flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_list_repairs(self, client: Mobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            with client.workflows.flows.with_streaming_response.list_repairs(
                "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            ) as response:
                assert not response.is_closed
                assert response.http_request.headers.get("X-Stainless-Lang") == "python"

                flow = response.parse()
                assert_matches_type(FlowListRepairsResponse, flow, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_list_repairs(self, client: Mobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            with pytest.raises(ValueError, match=r"Expected a non-empty value for `flow_id` but received ''"):
                client.workflows.flows.with_raw_response.list_repairs(
                    "",
                )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_replace_document(self, client: Mobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            flow = client.workflows.flows.replace_document(
                flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                document={
                    "$schema": "https://api.mobilerun.ai/v1/flows/document-schema",
                    "name": "Save a note as a file",
                    "on": {
                        "custom": {
                            "inputs": {
                                "properties": {"text": {"type": "string"}},
                                "required": ["text"],
                                "type": "object",
                            }
                        }
                    },
                    "steps": [
                        {
                            "id": "save",
                            "uses": "files.upload",
                            "with": {
                                "content": "{{event.payload.text}}",
                                "filename": "note.txt",
                                "mimeType": "text/plain",
                            },
                        },
                        {
                            "id": "notify",
                            "uses": "webhooks.send",
                            "with": {
                                "data": {"fileId": "{{steps.save.body.fileId}}"},
                                "endpointId": "00000000-0000-0000-0000-000000000000",
                            },
                        },
                    ],
                    "version": 1,
                },
            )

        assert_matches_type(FlowReplaceDocumentResponse, flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_replace_document(self, client: Mobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            response = client.workflows.flows.with_raw_response.replace_document(
                flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                document={
                    "$schema": "https://api.mobilerun.ai/v1/flows/document-schema",
                    "name": "Save a note as a file",
                    "on": {
                        "custom": {
                            "inputs": {
                                "properties": {"text": {"type": "string"}},
                                "required": ["text"],
                                "type": "object",
                            }
                        }
                    },
                    "steps": [
                        {
                            "id": "save",
                            "uses": "files.upload",
                            "with": {
                                "content": "{{event.payload.text}}",
                                "filename": "note.txt",
                                "mimeType": "text/plain",
                            },
                        },
                        {
                            "id": "notify",
                            "uses": "webhooks.send",
                            "with": {
                                "data": {"fileId": "{{steps.save.body.fileId}}"},
                                "endpointId": "00000000-0000-0000-0000-000000000000",
                            },
                        },
                    ],
                    "version": 1,
                },
            )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        flow = response.parse()
        assert_matches_type(FlowReplaceDocumentResponse, flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_replace_document(self, client: Mobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            with client.workflows.flows.with_streaming_response.replace_document(
                flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                document={
                    "$schema": "https://api.mobilerun.ai/v1/flows/document-schema",
                    "name": "Save a note as a file",
                    "on": {
                        "custom": {
                            "inputs": {
                                "properties": {"text": {"type": "string"}},
                                "required": ["text"],
                                "type": "object",
                            }
                        }
                    },
                    "steps": [
                        {
                            "id": "save",
                            "uses": "files.upload",
                            "with": {
                                "content": "{{event.payload.text}}",
                                "filename": "note.txt",
                                "mimeType": "text/plain",
                            },
                        },
                        {
                            "id": "notify",
                            "uses": "webhooks.send",
                            "with": {
                                "data": {"fileId": "{{steps.save.body.fileId}}"},
                                "endpointId": "00000000-0000-0000-0000-000000000000",
                            },
                        },
                    ],
                    "version": 1,
                },
            ) as response:
                assert not response.is_closed
                assert response.http_request.headers.get("X-Stainless-Lang") == "python"

                flow = response.parse()
                assert_matches_type(FlowReplaceDocumentResponse, flow, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_replace_document(self, client: Mobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            with pytest.raises(ValueError, match=r"Expected a non-empty value for `flow_id` but received ''"):
                client.workflows.flows.with_raw_response.replace_document(
                    flow_id="",
                    document={
                        "$schema": "https://api.mobilerun.ai/v1/flows/document-schema",
                        "name": "Save a note as a file",
                        "on": {
                            "custom": {
                                "inputs": {
                                    "properties": {"text": {"type": "string"}},
                                    "required": ["text"],
                                    "type": "object",
                                }
                            }
                        },
                        "steps": [
                            {
                                "id": "save",
                                "uses": "files.upload",
                                "with": {
                                    "content": "{{event.payload.text}}",
                                    "filename": "note.txt",
                                    "mimeType": "text/plain",
                                },
                            },
                            {
                                "id": "notify",
                                "uses": "webhooks.send",
                                "with": {
                                    "data": {"fileId": "{{steps.save.body.fileId}}"},
                                    "endpointId": "00000000-0000-0000-0000-000000000000",
                                },
                            },
                        ],
                        "version": 1,
                    },
                )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_retrieve_document(self, client: Mobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            flow = client.workflows.flows.retrieve_document(
                "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            )

        assert_matches_type(FlowRetrieveDocumentResponse, flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_retrieve_document(self, client: Mobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            response = client.workflows.flows.with_raw_response.retrieve_document(
                "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        flow = response.parse()
        assert_matches_type(FlowRetrieveDocumentResponse, flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_retrieve_document(self, client: Mobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            with client.workflows.flows.with_streaming_response.retrieve_document(
                "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            ) as response:
                assert not response.is_closed
                assert response.http_request.headers.get("X-Stainless-Lang") == "python"

                flow = response.parse()
                assert_matches_type(FlowRetrieveDocumentResponse, flow, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_retrieve_document(self, client: Mobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            with pytest.raises(ValueError, match=r"Expected a non-empty value for `flow_id` but received ''"):
                client.workflows.flows.with_raw_response.retrieve_document(
                    "",
                )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_retrieve_repair(self, client: Mobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            flow = client.workflows.flows.retrieve_repair(
                episode_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            )

        assert_matches_type(FlowRetrieveRepairResponse, flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_retrieve_repair(self, client: Mobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            response = client.workflows.flows.with_raw_response.retrieve_repair(
                episode_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        flow = response.parse()
        assert_matches_type(FlowRetrieveRepairResponse, flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_retrieve_repair(self, client: Mobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            with client.workflows.flows.with_streaming_response.retrieve_repair(
                episode_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            ) as response:
                assert not response.is_closed
                assert response.http_request.headers.get("X-Stainless-Lang") == "python"

                flow = response.parse()
                assert_matches_type(FlowRetrieveRepairResponse, flow, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_retrieve_repair(self, client: Mobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            with pytest.raises(ValueError, match=r"Expected a non-empty value for `flow_id` but received ''"):
                client.workflows.flows.with_raw_response.retrieve_repair(
                    episode_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                    flow_id="",
                )

            with pytest.raises(ValueError, match=r"Expected a non-empty value for `episode_id` but received ''"):
                client.workflows.flows.with_raw_response.retrieve_repair(
                    episode_id="",
                    flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_run(self, client: Mobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            flow = client.workflows.flows.run(
                flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            )

        assert_matches_type(FlowRunResponse, flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_run_with_all_params(self, client: Mobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            flow = client.workflows.flows.run(
                flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                capture_screenshots=True,
                payload={"foo": "bar"},
            )

        assert_matches_type(FlowRunResponse, flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_run(self, client: Mobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            response = client.workflows.flows.with_raw_response.run(
                flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        flow = response.parse()
        assert_matches_type(FlowRunResponse, flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_run(self, client: Mobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            with client.workflows.flows.with_streaming_response.run(
                flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            ) as response:
                assert not response.is_closed
                assert response.http_request.headers.get("X-Stainless-Lang") == "python"

                flow = response.parse()
                assert_matches_type(FlowRunResponse, flow, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_run(self, client: Mobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            with pytest.raises(ValueError, match=r"Expected a non-empty value for `flow_id` but received ''"):
                client.workflows.flows.with_raw_response.run(
                    flow_id="",
                )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_template_context(self, client: Mobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            flow = client.workflows.flows.template_context()

        assert_matches_type(FlowTemplateContextResponse, flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_template_context_with_all_params(self, client: Mobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            flow = client.workflows.flows.template_context(
                template_resolution_version=2,
            )

        assert_matches_type(FlowTemplateContextResponse, flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_template_context(self, client: Mobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            response = client.workflows.flows.with_raw_response.template_context()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        flow = response.parse()
        assert_matches_type(FlowTemplateContextResponse, flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_template_context(self, client: Mobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            with client.workflows.flows.with_streaming_response.template_context() as response:
                assert not response.is_closed
                assert response.http_request.headers.get("X-Stainless-Lang") == "python"

                flow = response.parse()
                assert_matches_type(FlowTemplateContextResponse, flow, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_unblock(self, client: Mobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            flow = client.workflows.flows.unblock(
                "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            )

        assert_matches_type(FlowUnblockResponse, flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_unblock(self, client: Mobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            response = client.workflows.flows.with_raw_response.unblock(
                "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        flow = response.parse()
        assert_matches_type(FlowUnblockResponse, flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_unblock(self, client: Mobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            with client.workflows.flows.with_streaming_response.unblock(
                "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            ) as response:
                assert not response.is_closed
                assert response.http_request.headers.get("X-Stainless-Lang") == "python"

                flow = response.parse()
                assert_matches_type(FlowUnblockResponse, flow, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_unblock(self, client: Mobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            with pytest.raises(ValueError, match=r"Expected a non-empty value for `flow_id` but received ''"):
                client.workflows.flows.with_raw_response.unblock(
                    "",
                )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_validate_overload_1(self, client: Mobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            flow = client.workflows.flows.validate(
                actions=[
                    {
                        "action_id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                        "position": 0,
                    }
                ],
                name="x",
            )

        assert_matches_type(FlowValidateResponse, flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_validate_with_all_params_overload_1(self, client: Mobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            flow = client.workflows.flows.validate(
                actions=[
                    {
                        "action_id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                        "position": 0,
                        "children": [
                            {
                                "action_id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                                "position": 0,
                                "continue_on_error": True,
                                "key": "key",
                                "name_override": "x",
                                "overrides": {"params": {"foo": "bar"}},
                                "recording_enabled": True,
                            }
                        ],
                        "continue_on_error": True,
                        "key": "key",
                        "name_override": "x",
                        "overrides": {"params": {"foo": "bar"}},
                        "recording_enabled": True,
                    }
                ],
                name="x",
                cooldown_scope="flow",
                cooldown_seconds=0,
                delivery={
                    "destination": "mobilerun",
                    "folder": "x",
                    "recording": {"filename": "x"},
                    "screenshots": {},
                },
                description="description",
                device_ids=["182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e"],
                enabled=True,
                health_monitoring_enabled=True,
                notify_on_failure=True,
                notify_on_success=True,
                notify_webhook_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                owner_wake="final",
                recording_enabled=True,
                recording_policy={"mode": "off"},
                save_sandbox_logs=True,
                self_healing_enabled=True,
                self_healing_max_attempts=1,
                trigger_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            )

        assert_matches_type(FlowValidateResponse, flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_validate_overload_1(self, client: Mobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            response = client.workflows.flows.with_raw_response.validate(
                actions=[
                    {
                        "action_id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                        "position": 0,
                    }
                ],
                name="x",
            )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        flow = response.parse()
        assert_matches_type(FlowValidateResponse, flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_validate_overload_1(self, client: Mobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            with client.workflows.flows.with_streaming_response.validate(
                actions=[
                    {
                        "action_id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                        "position": 0,
                    }
                ],
                name="x",
            ) as response:
                assert not response.is_closed
                assert response.http_request.headers.get("X-Stainless-Lang") == "python"

                flow = response.parse()
                assert_matches_type(FlowValidateResponse, flow, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_validate_overload_2(self, client: Mobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            flow = client.workflows.flows.validate(
                draft={
                    "actions": [
                        {
                            "catalog_entry_id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                            "name": "name",
                            "position": 0,
                            "role": "role",
                        }
                    ],
                    "flow": {},
                    "trigger": {"foo": "bar"},
                },
            )

        assert_matches_type(FlowValidateResponse, flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_validate_with_all_params_overload_2(self, client: Mobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            flow = client.workflows.flows.validate(
                draft={
                    "actions": [
                        {
                            "catalog_entry_id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                            "name": "name",
                            "position": 0,
                            "role": "role",
                            "description": "description",
                            "params": {"foo": "bar"},
                        }
                    ],
                    "flow": {
                        "cooldown_scope": "flow",
                        "cooldown_seconds": 0,
                        "delivery": {
                            "destination": "mobilerun",
                            "folder": "x",
                            "recording": {"filename": "x"},
                            "screenshots": {},
                        },
                        "description": "description",
                        "device_ids": ["182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e"],
                        "execution_mode": "device",
                        "health_monitoring_enabled": True,
                        "name": "x",
                        "recording_policy": {"mode": "off"},
                        "self_healing_enabled": True,
                        "self_healing_max_attempts": 1,
                    },
                    "trigger": {"foo": "bar"},
                },
                agent_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                contract={
                    "deliverable": "none",
                    "execution_target": {
                        "api_key": {"full": True},
                        "function_id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                        "kind": "function",
                        "manifest_sha256": "ecc2efdd09bd231a9ad9bd2aada37aa7ccc3d38a03cc25beb6c28aa0aaa316be",
                        "sha256": "ecc2efdd09bd231a9ad9bd2aada37aa7ccc3d38a03cc25beb6c28aa0aaa316be",
                        "version": 1,
                    },
                    "integration_role": "integrationRole",
                    "meta": {
                        "flow": {
                            "health_monitoring_enabled": True,
                            "self_healing_enabled": True,
                            "self_healing_max_attempts": 1,
                            "recording_mode": "off",
                            "result_delivery": "none",
                        },
                        "sink": {
                            "type": "chat",
                            "endpoint_id": "endpointId",
                        },
                        "timezone": "timezone",
                        "trigger": {
                            "cadence": "cadence",
                            "event_type": "eventType",
                            "schedule_rule": {
                                "type": "once",
                                "date_time": "dateTime",
                                "expression": "expression",
                                "jitter": {
                                    "after_minutes": 0,
                                    "before_minutes": 0,
                                },
                                "rrule": "rrule",
                            },
                            "timezone": "timezone",
                            "type": "schedule",
                            "activation": "event",
                        },
                        "verification": "rules",
                        "cloud_actions": [
                            {
                                "method": "method",
                                "role": "role",
                            }
                        ],
                        "output_filename": "outputFilename",
                        "version": 1,
                    },
                    "producer_roles": ["string"],
                    "profile": "agent_routine",
                    "slug": "slug",
                    "upload_role": "uploadRole",
                },
                verify={
                    "device_id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                    "payload": {"foo": "bar"},
                },
            )

        assert_matches_type(FlowValidateResponse, flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_validate_overload_2(self, client: Mobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            response = client.workflows.flows.with_raw_response.validate(
                draft={
                    "actions": [
                        {
                            "catalog_entry_id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                            "name": "name",
                            "position": 0,
                            "role": "role",
                        }
                    ],
                    "flow": {},
                    "trigger": {"foo": "bar"},
                },
            )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        flow = response.parse()
        assert_matches_type(FlowValidateResponse, flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_validate_overload_2(self, client: Mobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            with client.workflows.flows.with_streaming_response.validate(
                draft={
                    "actions": [
                        {
                            "catalog_entry_id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                            "name": "name",
                            "position": 0,
                            "role": "role",
                        }
                    ],
                    "flow": {},
                    "trigger": {"foo": "bar"},
                },
            ) as response:
                assert not response.is_closed
                assert response.http_request.headers.get("X-Stainless-Lang") == "python"

                flow = response.parse()
                assert_matches_type(FlowValidateResponse, flow, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_validate_document(self, client: Mobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            flow = client.workflows.flows.validate_document(
                document={
                    "$schema": "https://api.mobilerun.ai/v1/flows/document-schema",
                    "name": "Save a note as a file",
                    "on": {
                        "custom": {
                            "inputs": {
                                "properties": {"text": {"type": "string"}},
                                "required": ["text"],
                                "type": "object",
                            }
                        }
                    },
                    "steps": [
                        {
                            "id": "save",
                            "uses": "files.upload",
                            "with": {
                                "content": "{{event.payload.text}}",
                                "filename": "note.txt",
                                "mimeType": "text/plain",
                            },
                        },
                        {
                            "id": "notify",
                            "uses": "webhooks.send",
                            "with": {
                                "data": {"fileId": "{{steps.save.body.fileId}}"},
                                "endpointId": "00000000-0000-0000-0000-000000000000",
                            },
                        },
                    ],
                    "version": 1,
                },
            )

        assert_matches_type(FlowValidateDocumentResponse, flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_validate_document(self, client: Mobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            response = client.workflows.flows.with_raw_response.validate_document(
                document={
                    "$schema": "https://api.mobilerun.ai/v1/flows/document-schema",
                    "name": "Save a note as a file",
                    "on": {
                        "custom": {
                            "inputs": {
                                "properties": {"text": {"type": "string"}},
                                "required": ["text"],
                                "type": "object",
                            }
                        }
                    },
                    "steps": [
                        {
                            "id": "save",
                            "uses": "files.upload",
                            "with": {
                                "content": "{{event.payload.text}}",
                                "filename": "note.txt",
                                "mimeType": "text/plain",
                            },
                        },
                        {
                            "id": "notify",
                            "uses": "webhooks.send",
                            "with": {
                                "data": {"fileId": "{{steps.save.body.fileId}}"},
                                "endpointId": "00000000-0000-0000-0000-000000000000",
                            },
                        },
                    ],
                    "version": 1,
                },
            )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        flow = response.parse()
        assert_matches_type(FlowValidateDocumentResponse, flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_validate_document(self, client: Mobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            with client.workflows.flows.with_streaming_response.validate_document(
                document={
                    "$schema": "https://api.mobilerun.ai/v1/flows/document-schema",
                    "name": "Save a note as a file",
                    "on": {
                        "custom": {
                            "inputs": {
                                "properties": {"text": {"type": "string"}},
                                "required": ["text"],
                                "type": "object",
                            }
                        }
                    },
                    "steps": [
                        {
                            "id": "save",
                            "uses": "files.upload",
                            "with": {
                                "content": "{{event.payload.text}}",
                                "filename": "note.txt",
                                "mimeType": "text/plain",
                            },
                        },
                        {
                            "id": "notify",
                            "uses": "webhooks.send",
                            "with": {
                                "data": {"fileId": "{{steps.save.body.fileId}}"},
                                "endpointId": "00000000-0000-0000-0000-000000000000",
                            },
                        },
                    ],
                    "version": 1,
                },
            ) as response:
                assert not response.is_closed
                assert response.http_request.headers.get("X-Stainless-Lang") == "python"

                flow = response.parse()
                assert_matches_type(FlowValidateDocumentResponse, flow, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_verify(self, client: Mobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            flow = client.workflows.flows.verify(
                flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                invocation_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            )

        assert_matches_type(FlowVerifyResponse, flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_verify_with_all_params(self, client: Mobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            flow = client.workflows.flows.verify(
                flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                invocation_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                device_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                payload={"foo": "bar"},
            )

        assert_matches_type(FlowVerifyResponse, flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_verify(self, client: Mobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            response = client.workflows.flows.with_raw_response.verify(
                flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                invocation_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        flow = response.parse()
        assert_matches_type(FlowVerifyResponse, flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_verify(self, client: Mobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            with client.workflows.flows.with_streaming_response.verify(
                flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                invocation_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            ) as response:
                assert not response.is_closed
                assert response.http_request.headers.get("X-Stainless-Lang") == "python"

                flow = response.parse()
                assert_matches_type(FlowVerifyResponse, flow, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_verify(self, client: Mobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            with pytest.raises(ValueError, match=r"Expected a non-empty value for `flow_id` but received ''"):
                client.workflows.flows.with_raw_response.verify(
                    flow_id="",
                    invocation_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                )


class TestAsyncFlows:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create(self, async_client: AsyncMobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            flow = await async_client.workflows.flows.create(
                name="Daily report",
            )

        assert_matches_type(FlowCreateResponse, flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create_with_all_params(self, async_client: AsyncMobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            flow = await async_client.workflows.flows.create(
                name="Daily report",
                actions=[
                    {
                        "action_id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                        "position": 0,
                        "children": [
                            {
                                "action_id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                                "position": 0,
                                "continue_on_error": True,
                                "key": "key",
                                "name_override": "x",
                                "overrides": {"params": {"foo": "bar"}},
                                "recording_enabled": True,
                            }
                        ],
                        "continue_on_error": True,
                        "key": "key",
                        "name_override": "x",
                        "overrides": {"params": {"foo": "bar"}},
                        "recording_enabled": True,
                    }
                ],
                cooldown_scope="flow",
                cooldown_seconds=0,
                delivery={
                    "destination": "mobilerun",
                    "folder": "x",
                    "recording": {"filename": "x"},
                    "screenshots": {},
                },
                description="description",
                device_ids=["182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e"],
                enabled=True,
                health_monitoring_enabled=True,
                notify_on_failure=True,
                notify_on_success=True,
                notify_webhook_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                owner_wake="final",
                recording_enabled=True,
                recording_policy={"mode": "off"},
                save_sandbox_logs=True,
                self_healing_enabled=True,
                self_healing_max_attempts=1,
                trigger={
                    "activation": "event",
                    "name": "x",
                    "conditions": {
                        "all": [{}],
                        "any": [{}],
                    },
                    "custom_payload_schema": {"foo": "bar"},
                    "description": "description",
                    "event_type": "eventType",
                    "payload": {"foo": "bar"},
                    "schedule_rule": {
                        "type": "once",
                        "date_time": "dateTime",
                        "expression": "expression",
                        "jitter": {
                            "after_minutes": 0,
                            "before_minutes": 0,
                        },
                        "rrule": "rrule",
                    },
                    "timezone": "timezone",
                },
                trigger_id="3f2b8c4e-5a1d-4e6f-9b7a-2c1d0e9f8a7b",
            )

        assert_matches_type(FlowCreateResponse, flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_create(self, async_client: AsyncMobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            response = await async_client.workflows.flows.with_raw_response.create(
                name="Daily report",
            )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        flow = await response.parse()
        assert_matches_type(FlowCreateResponse, flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_create(self, async_client: AsyncMobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            async with async_client.workflows.flows.with_streaming_response.create(
                name="Daily report",
            ) as response:
                assert not response.is_closed
                assert response.http_request.headers.get("X-Stainless-Lang") == "python"

                flow = await response.parse()
                assert_matches_type(FlowCreateResponse, flow, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_retrieve(self, async_client: AsyncMobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            flow = await async_client.workflows.flows.retrieve(
                "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            )

        assert_matches_type(FlowRetrieveResponse, flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_retrieve(self, async_client: AsyncMobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            response = await async_client.workflows.flows.with_raw_response.retrieve(
                "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        flow = await response.parse()
        assert_matches_type(FlowRetrieveResponse, flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_retrieve(self, async_client: AsyncMobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            async with async_client.workflows.flows.with_streaming_response.retrieve(
                "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            ) as response:
                assert not response.is_closed
                assert response.http_request.headers.get("X-Stainless-Lang") == "python"

                flow = await response.parse()
                assert_matches_type(FlowRetrieveResponse, flow, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_retrieve(self, async_client: AsyncMobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            with pytest.raises(ValueError, match=r"Expected a non-empty value for `flow_id` but received ''"):
                await async_client.workflows.flows.with_raw_response.retrieve(
                    "",
                )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_update(self, async_client: AsyncMobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            flow = await async_client.workflows.flows.update(
                flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            )

        assert_matches_type(FlowUpdateResponse, flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_update_with_all_params(self, async_client: AsyncMobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            flow = await async_client.workflows.flows.update(
                flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                actions=[
                    {
                        "action_id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                        "position": 0,
                        "children": [
                            {
                                "action_id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                                "position": 0,
                                "continue_on_error": True,
                                "key": "key",
                                "name_override": "x",
                                "overrides": {"params": {"foo": "bar"}},
                                "recording_enabled": True,
                            }
                        ],
                        "continue_on_error": True,
                        "key": "key",
                        "name_override": "x",
                        "overrides": {"params": {"foo": "bar"}},
                        "recording_enabled": True,
                    }
                ],
                cooldown_scope="flow",
                cooldown_seconds=0,
                delivery={
                    "destination": "mobilerun",
                    "folder": "x",
                    "recording": {"filename": "x"},
                    "screenshots": {},
                },
                description="description",
                device_ids=["182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e"],
                enabled=True,
                health_monitoring_enabled=True,
                lifecycle_status="enabled",
                name="x",
                notify_on_failure=True,
                notify_on_success=True,
                notify_webhook_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                owner_wake="final",
                recording_enabled=True,
                recording_policy={"mode": "off"},
                save_sandbox_logs=True,
                self_healing_enabled=True,
                self_healing_max_attempts=1,
                trigger={
                    "activation": "event",
                    "conditions": {
                        "all": [{}],
                        "any": [{}],
                    },
                    "custom_payload_schema": {"foo": "bar"},
                    "description": "description",
                    "event_type": "eventType",
                    "name": "x",
                    "payload": {"foo": "bar"},
                    "schedule_rule": {
                        "type": "once",
                        "date_time": "dateTime",
                        "expression": "expression",
                        "jitter": {
                            "after_minutes": 0,
                            "before_minutes": 0,
                        },
                        "rrule": "rrule",
                    },
                    "timezone": "timezone",
                },
                trigger_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            )

        assert_matches_type(FlowUpdateResponse, flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_update(self, async_client: AsyncMobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            response = await async_client.workflows.flows.with_raw_response.update(
                flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        flow = await response.parse()
        assert_matches_type(FlowUpdateResponse, flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_update(self, async_client: AsyncMobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            async with async_client.workflows.flows.with_streaming_response.update(
                flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            ) as response:
                assert not response.is_closed
                assert response.http_request.headers.get("X-Stainless-Lang") == "python"

                flow = await response.parse()
                assert_matches_type(FlowUpdateResponse, flow, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_update(self, async_client: AsyncMobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            with pytest.raises(ValueError, match=r"Expected a non-empty value for `flow_id` but received ''"):
                await async_client.workflows.flows.with_raw_response.update(
                    flow_id="",
                )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list(self, async_client: AsyncMobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            flow = await async_client.workflows.flows.list()

        assert_matches_type(FlowListResponse, flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list_with_all_params(self, async_client: AsyncMobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            flow = await async_client.workflows.flows.list(
                agent_id=["unassigned"],
                created_by="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                enabled="true",
                mine="true",
                order_by="name",
                order_by_direction="asc",
                page=1,
                page_size=1,
                search="x",
                status=["healthy"],
                trigger_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            )

        assert_matches_type(FlowListResponse, flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_list(self, async_client: AsyncMobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            response = await async_client.workflows.flows.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        flow = await response.parse()
        assert_matches_type(FlowListResponse, flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncMobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            async with async_client.workflows.flows.with_streaming_response.list() as response:
                assert not response.is_closed
                assert response.http_request.headers.get("X-Stainless-Lang") == "python"

                flow = await response.parse()
                assert_matches_type(FlowListResponse, flow, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_delete(self, async_client: AsyncMobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            flow = await async_client.workflows.flows.delete(
                "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            )

        assert_matches_type(FlowDeleteResponse, flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_delete(self, async_client: AsyncMobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            response = await async_client.workflows.flows.with_raw_response.delete(
                "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        flow = await response.parse()
        assert_matches_type(FlowDeleteResponse, flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_delete(self, async_client: AsyncMobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            async with async_client.workflows.flows.with_streaming_response.delete(
                "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            ) as response:
                assert not response.is_closed
                assert response.http_request.headers.get("X-Stainless-Lang") == "python"

                flow = await response.parse()
                assert_matches_type(FlowDeleteResponse, flow, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_delete(self, async_client: AsyncMobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            with pytest.raises(ValueError, match=r"Expected a non-empty value for `flow_id` but received ''"):
                await async_client.workflows.flows.with_raw_response.delete(
                    "",
                )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_activate(self, async_client: AsyncMobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            flow = await async_client.workflows.flows.activate(
                flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                verification_execution_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            )

        assert_matches_type(FlowActivateResponse, flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_activate(self, async_client: AsyncMobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            response = await async_client.workflows.flows.with_raw_response.activate(
                flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                verification_execution_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        flow = await response.parse()
        assert_matches_type(FlowActivateResponse, flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_activate(self, async_client: AsyncMobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            async with async_client.workflows.flows.with_streaming_response.activate(
                flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                verification_execution_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            ) as response:
                assert not response.is_closed
                assert response.http_request.headers.get("X-Stainless-Lang") == "python"

                flow = await response.parse()
                assert_matches_type(FlowActivateResponse, flow, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_activate(self, async_client: AsyncMobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            with pytest.raises(ValueError, match=r"Expected a non-empty value for `flow_id` but received ''"):
                await async_client.workflows.flows.with_raw_response.activate(
                    flow_id="",
                    verification_execution_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_capacity(self, async_client: AsyncMobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            flow = await async_client.workflows.flows.capacity()

        assert_matches_type(FlowCapacityResponse, flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_capacity_with_all_params(self, async_client: AsyncMobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            flow = await async_client.workflows.flows.capacity(
                agent_id="unassigned",
            )

        assert_matches_type(FlowCapacityResponse, flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_capacity(self, async_client: AsyncMobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            response = await async_client.workflows.flows.with_raw_response.capacity()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        flow = await response.parse()
        assert_matches_type(FlowCapacityResponse, flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_capacity(self, async_client: AsyncMobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            async with async_client.workflows.flows.with_streaming_response.capacity() as response:
                assert not response.is_closed
                assert response.http_request.headers.get("X-Stainless-Lang") == "python"

                flow = await response.parse()
                assert_matches_type(FlowCapacityResponse, flow, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_clone(self, async_client: AsyncMobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            flow = await async_client.workflows.flows.clone(
                flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            )

        assert_matches_type(FlowCloneResponse, flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_clone_with_all_params(self, async_client: AsyncMobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            flow = await async_client.workflows.flows.clone(
                flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                device_ids=["182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e"],
                name="x",
            )

        assert_matches_type(FlowCloneResponse, flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_clone(self, async_client: AsyncMobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            response = await async_client.workflows.flows.with_raw_response.clone(
                flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        flow = await response.parse()
        assert_matches_type(FlowCloneResponse, flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_clone(self, async_client: AsyncMobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            async with async_client.workflows.flows.with_streaming_response.clone(
                flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            ) as response:
                assert not response.is_closed
                assert response.http_request.headers.get("X-Stainless-Lang") == "python"

                flow = await response.parse()
                assert_matches_type(FlowCloneResponse, flow, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_clone(self, async_client: AsyncMobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            with pytest.raises(ValueError, match=r"Expected a non-empty value for `flow_id` but received ''"):
                await async_client.workflows.flows.with_raw_response.clone(
                    flow_id="",
                )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create_from_document(self, async_client: AsyncMobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            flow = await async_client.workflows.flows.create_from_document(
                document={
                    "$schema": "https://api.mobilerun.ai/v1/flows/document-schema",
                    "name": "Save a note as a file",
                    "on": {
                        "custom": {
                            "inputs": {
                                "properties": {"text": {"type": "string"}},
                                "required": ["text"],
                                "type": "object",
                            }
                        }
                    },
                    "steps": [
                        {
                            "id": "save",
                            "uses": "files.upload",
                            "with": {
                                "content": "{{event.payload.text}}",
                                "filename": "note.txt",
                                "mimeType": "text/plain",
                            },
                        },
                        {
                            "id": "notify",
                            "uses": "webhooks.send",
                            "with": {
                                "data": {"fileId": "{{steps.save.body.fileId}}"},
                                "endpointId": "00000000-0000-0000-0000-000000000000",
                            },
                        },
                    ],
                    "version": 1,
                },
            )

        assert_matches_type(FlowCreateFromDocumentResponse, flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_create_from_document(self, async_client: AsyncMobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            response = await async_client.workflows.flows.with_raw_response.create_from_document(
                document={
                    "$schema": "https://api.mobilerun.ai/v1/flows/document-schema",
                    "name": "Save a note as a file",
                    "on": {
                        "custom": {
                            "inputs": {
                                "properties": {"text": {"type": "string"}},
                                "required": ["text"],
                                "type": "object",
                            }
                        }
                    },
                    "steps": [
                        {
                            "id": "save",
                            "uses": "files.upload",
                            "with": {
                                "content": "{{event.payload.text}}",
                                "filename": "note.txt",
                                "mimeType": "text/plain",
                            },
                        },
                        {
                            "id": "notify",
                            "uses": "webhooks.send",
                            "with": {
                                "data": {"fileId": "{{steps.save.body.fileId}}"},
                                "endpointId": "00000000-0000-0000-0000-000000000000",
                            },
                        },
                    ],
                    "version": 1,
                },
            )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        flow = await response.parse()
        assert_matches_type(FlowCreateFromDocumentResponse, flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_create_from_document(self, async_client: AsyncMobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            async with async_client.workflows.flows.with_streaming_response.create_from_document(
                document={
                    "$schema": "https://api.mobilerun.ai/v1/flows/document-schema",
                    "name": "Save a note as a file",
                    "on": {
                        "custom": {
                            "inputs": {
                                "properties": {"text": {"type": "string"}},
                                "required": ["text"],
                                "type": "object",
                            }
                        }
                    },
                    "steps": [
                        {
                            "id": "save",
                            "uses": "files.upload",
                            "with": {
                                "content": "{{event.payload.text}}",
                                "filename": "note.txt",
                                "mimeType": "text/plain",
                            },
                        },
                        {
                            "id": "notify",
                            "uses": "webhooks.send",
                            "with": {
                                "data": {"fileId": "{{steps.save.body.fileId}}"},
                                "endpointId": "00000000-0000-0000-0000-000000000000",
                            },
                        },
                    ],
                    "version": 1,
                },
            ) as response:
                assert not response.is_closed
                assert response.http_request.headers.get("X-Stainless-Lang") == "python"

                flow = await response.parse()
                assert_matches_type(FlowCreateFromDocumentResponse, flow, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_delivery_options(self, async_client: AsyncMobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            flow = await async_client.workflows.flows.delivery_options(
                "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            )

        assert_matches_type(FlowDeliveryOptionsResponse, flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_delivery_options(self, async_client: AsyncMobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            response = await async_client.workflows.flows.with_raw_response.delivery_options(
                "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        flow = await response.parse()
        assert_matches_type(FlowDeliveryOptionsResponse, flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_delivery_options(self, async_client: AsyncMobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            async with async_client.workflows.flows.with_streaming_response.delivery_options(
                "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            ) as response:
                assert not response.is_closed
                assert response.http_request.headers.get("X-Stainless-Lang") == "python"

                flow = await response.parse()
                assert_matches_type(FlowDeliveryOptionsResponse, flow, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_delivery_options(self, async_client: AsyncMobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            with pytest.raises(ValueError, match=r"Expected a non-empty value for `flow_id` but received ''"):
                await async_client.workflows.flows.with_raw_response.delivery_options(
                    "",
                )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_document_schema(self, async_client: AsyncMobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            flow = await async_client.workflows.flows.document_schema()

        assert_matches_type(FlowDocumentSchemaResponse, flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_document_schema_with_all_params(self, async_client: AsyncMobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            flow = await async_client.workflows.flows.document_schema(
                profile="agent_routine",
            )

        assert_matches_type(FlowDocumentSchemaResponse, flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_document_schema(self, async_client: AsyncMobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            response = await async_client.workflows.flows.with_raw_response.document_schema()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        flow = await response.parse()
        assert_matches_type(FlowDocumentSchemaResponse, flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_document_schema(self, async_client: AsyncMobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            async with async_client.workflows.flows.with_streaming_response.document_schema() as response:
                assert not response.is_closed
                assert response.http_request.headers.get("X-Stainless-Lang") == "python"

                flow = await response.parse()
                assert_matches_type(FlowDocumentSchemaResponse, flow, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_dry_run(self, async_client: AsyncMobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            flow = await async_client.workflows.flows.dry_run(
                flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            )

        assert_matches_type(FlowDryRunResponse, flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_dry_run_with_all_params(self, async_client: AsyncMobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            flow = await async_client.workflows.flows.dry_run(
                flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                payload={"foo": "bar"},
            )

        assert_matches_type(FlowDryRunResponse, flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_dry_run(self, async_client: AsyncMobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            response = await async_client.workflows.flows.with_raw_response.dry_run(
                flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        flow = await response.parse()
        assert_matches_type(FlowDryRunResponse, flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_dry_run(self, async_client: AsyncMobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            async with async_client.workflows.flows.with_streaming_response.dry_run(
                flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            ) as response:
                assert not response.is_closed
                assert response.http_request.headers.get("X-Stainless-Lang") == "python"

                flow = await response.parse()
                assert_matches_type(FlowDryRunResponse, flow, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_dry_run(self, async_client: AsyncMobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            with pytest.raises(ValueError, match=r"Expected a non-empty value for `flow_id` but received ''"):
                await async_client.workflows.flows.with_raw_response.dry_run(
                    flow_id="",
                )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list_repairs(self, async_client: AsyncMobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            flow = await async_client.workflows.flows.list_repairs(
                "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            )

        assert_matches_type(FlowListRepairsResponse, flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_list_repairs(self, async_client: AsyncMobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            response = await async_client.workflows.flows.with_raw_response.list_repairs(
                "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        flow = await response.parse()
        assert_matches_type(FlowListRepairsResponse, flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_list_repairs(self, async_client: AsyncMobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            async with async_client.workflows.flows.with_streaming_response.list_repairs(
                "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            ) as response:
                assert not response.is_closed
                assert response.http_request.headers.get("X-Stainless-Lang") == "python"

                flow = await response.parse()
                assert_matches_type(FlowListRepairsResponse, flow, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_list_repairs(self, async_client: AsyncMobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            with pytest.raises(ValueError, match=r"Expected a non-empty value for `flow_id` but received ''"):
                await async_client.workflows.flows.with_raw_response.list_repairs(
                    "",
                )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_replace_document(self, async_client: AsyncMobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            flow = await async_client.workflows.flows.replace_document(
                flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                document={
                    "$schema": "https://api.mobilerun.ai/v1/flows/document-schema",
                    "name": "Save a note as a file",
                    "on": {
                        "custom": {
                            "inputs": {
                                "properties": {"text": {"type": "string"}},
                                "required": ["text"],
                                "type": "object",
                            }
                        }
                    },
                    "steps": [
                        {
                            "id": "save",
                            "uses": "files.upload",
                            "with": {
                                "content": "{{event.payload.text}}",
                                "filename": "note.txt",
                                "mimeType": "text/plain",
                            },
                        },
                        {
                            "id": "notify",
                            "uses": "webhooks.send",
                            "with": {
                                "data": {"fileId": "{{steps.save.body.fileId}}"},
                                "endpointId": "00000000-0000-0000-0000-000000000000",
                            },
                        },
                    ],
                    "version": 1,
                },
            )

        assert_matches_type(FlowReplaceDocumentResponse, flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_replace_document(self, async_client: AsyncMobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            response = await async_client.workflows.flows.with_raw_response.replace_document(
                flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                document={
                    "$schema": "https://api.mobilerun.ai/v1/flows/document-schema",
                    "name": "Save a note as a file",
                    "on": {
                        "custom": {
                            "inputs": {
                                "properties": {"text": {"type": "string"}},
                                "required": ["text"],
                                "type": "object",
                            }
                        }
                    },
                    "steps": [
                        {
                            "id": "save",
                            "uses": "files.upload",
                            "with": {
                                "content": "{{event.payload.text}}",
                                "filename": "note.txt",
                                "mimeType": "text/plain",
                            },
                        },
                        {
                            "id": "notify",
                            "uses": "webhooks.send",
                            "with": {
                                "data": {"fileId": "{{steps.save.body.fileId}}"},
                                "endpointId": "00000000-0000-0000-0000-000000000000",
                            },
                        },
                    ],
                    "version": 1,
                },
            )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        flow = await response.parse()
        assert_matches_type(FlowReplaceDocumentResponse, flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_replace_document(self, async_client: AsyncMobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            async with async_client.workflows.flows.with_streaming_response.replace_document(
                flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                document={
                    "$schema": "https://api.mobilerun.ai/v1/flows/document-schema",
                    "name": "Save a note as a file",
                    "on": {
                        "custom": {
                            "inputs": {
                                "properties": {"text": {"type": "string"}},
                                "required": ["text"],
                                "type": "object",
                            }
                        }
                    },
                    "steps": [
                        {
                            "id": "save",
                            "uses": "files.upload",
                            "with": {
                                "content": "{{event.payload.text}}",
                                "filename": "note.txt",
                                "mimeType": "text/plain",
                            },
                        },
                        {
                            "id": "notify",
                            "uses": "webhooks.send",
                            "with": {
                                "data": {"fileId": "{{steps.save.body.fileId}}"},
                                "endpointId": "00000000-0000-0000-0000-000000000000",
                            },
                        },
                    ],
                    "version": 1,
                },
            ) as response:
                assert not response.is_closed
                assert response.http_request.headers.get("X-Stainless-Lang") == "python"

                flow = await response.parse()
                assert_matches_type(FlowReplaceDocumentResponse, flow, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_replace_document(self, async_client: AsyncMobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            with pytest.raises(ValueError, match=r"Expected a non-empty value for `flow_id` but received ''"):
                await async_client.workflows.flows.with_raw_response.replace_document(
                    flow_id="",
                    document={
                        "$schema": "https://api.mobilerun.ai/v1/flows/document-schema",
                        "name": "Save a note as a file",
                        "on": {
                            "custom": {
                                "inputs": {
                                    "properties": {"text": {"type": "string"}},
                                    "required": ["text"],
                                    "type": "object",
                                }
                            }
                        },
                        "steps": [
                            {
                                "id": "save",
                                "uses": "files.upload",
                                "with": {
                                    "content": "{{event.payload.text}}",
                                    "filename": "note.txt",
                                    "mimeType": "text/plain",
                                },
                            },
                            {
                                "id": "notify",
                                "uses": "webhooks.send",
                                "with": {
                                    "data": {"fileId": "{{steps.save.body.fileId}}"},
                                    "endpointId": "00000000-0000-0000-0000-000000000000",
                                },
                            },
                        ],
                        "version": 1,
                    },
                )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_retrieve_document(self, async_client: AsyncMobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            flow = await async_client.workflows.flows.retrieve_document(
                "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            )

        assert_matches_type(FlowRetrieveDocumentResponse, flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_retrieve_document(self, async_client: AsyncMobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            response = await async_client.workflows.flows.with_raw_response.retrieve_document(
                "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        flow = await response.parse()
        assert_matches_type(FlowRetrieveDocumentResponse, flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_retrieve_document(self, async_client: AsyncMobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            async with async_client.workflows.flows.with_streaming_response.retrieve_document(
                "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            ) as response:
                assert not response.is_closed
                assert response.http_request.headers.get("X-Stainless-Lang") == "python"

                flow = await response.parse()
                assert_matches_type(FlowRetrieveDocumentResponse, flow, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_retrieve_document(self, async_client: AsyncMobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            with pytest.raises(ValueError, match=r"Expected a non-empty value for `flow_id` but received ''"):
                await async_client.workflows.flows.with_raw_response.retrieve_document(
                    "",
                )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_retrieve_repair(self, async_client: AsyncMobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            flow = await async_client.workflows.flows.retrieve_repair(
                episode_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            )

        assert_matches_type(FlowRetrieveRepairResponse, flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_retrieve_repair(self, async_client: AsyncMobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            response = await async_client.workflows.flows.with_raw_response.retrieve_repair(
                episode_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        flow = await response.parse()
        assert_matches_type(FlowRetrieveRepairResponse, flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_retrieve_repair(self, async_client: AsyncMobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            async with async_client.workflows.flows.with_streaming_response.retrieve_repair(
                episode_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            ) as response:
                assert not response.is_closed
                assert response.http_request.headers.get("X-Stainless-Lang") == "python"

                flow = await response.parse()
                assert_matches_type(FlowRetrieveRepairResponse, flow, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_retrieve_repair(self, async_client: AsyncMobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            with pytest.raises(ValueError, match=r"Expected a non-empty value for `flow_id` but received ''"):
                await async_client.workflows.flows.with_raw_response.retrieve_repair(
                    episode_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                    flow_id="",
                )

            with pytest.raises(ValueError, match=r"Expected a non-empty value for `episode_id` but received ''"):
                await async_client.workflows.flows.with_raw_response.retrieve_repair(
                    episode_id="",
                    flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_run(self, async_client: AsyncMobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            flow = await async_client.workflows.flows.run(
                flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            )

        assert_matches_type(FlowRunResponse, flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_run_with_all_params(self, async_client: AsyncMobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            flow = await async_client.workflows.flows.run(
                flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                capture_screenshots=True,
                payload={"foo": "bar"},
            )

        assert_matches_type(FlowRunResponse, flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_run(self, async_client: AsyncMobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            response = await async_client.workflows.flows.with_raw_response.run(
                flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        flow = await response.parse()
        assert_matches_type(FlowRunResponse, flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_run(self, async_client: AsyncMobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            async with async_client.workflows.flows.with_streaming_response.run(
                flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            ) as response:
                assert not response.is_closed
                assert response.http_request.headers.get("X-Stainless-Lang") == "python"

                flow = await response.parse()
                assert_matches_type(FlowRunResponse, flow, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_run(self, async_client: AsyncMobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            with pytest.raises(ValueError, match=r"Expected a non-empty value for `flow_id` but received ''"):
                await async_client.workflows.flows.with_raw_response.run(
                    flow_id="",
                )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_template_context(self, async_client: AsyncMobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            flow = await async_client.workflows.flows.template_context()

        assert_matches_type(FlowTemplateContextResponse, flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_template_context_with_all_params(self, async_client: AsyncMobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            flow = await async_client.workflows.flows.template_context(
                template_resolution_version=2,
            )

        assert_matches_type(FlowTemplateContextResponse, flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_template_context(self, async_client: AsyncMobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            response = await async_client.workflows.flows.with_raw_response.template_context()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        flow = await response.parse()
        assert_matches_type(FlowTemplateContextResponse, flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_template_context(self, async_client: AsyncMobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            async with async_client.workflows.flows.with_streaming_response.template_context() as response:
                assert not response.is_closed
                assert response.http_request.headers.get("X-Stainless-Lang") == "python"

                flow = await response.parse()
                assert_matches_type(FlowTemplateContextResponse, flow, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_unblock(self, async_client: AsyncMobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            flow = await async_client.workflows.flows.unblock(
                "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            )

        assert_matches_type(FlowUnblockResponse, flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_unblock(self, async_client: AsyncMobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            response = await async_client.workflows.flows.with_raw_response.unblock(
                "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        flow = await response.parse()
        assert_matches_type(FlowUnblockResponse, flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_unblock(self, async_client: AsyncMobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            async with async_client.workflows.flows.with_streaming_response.unblock(
                "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            ) as response:
                assert not response.is_closed
                assert response.http_request.headers.get("X-Stainless-Lang") == "python"

                flow = await response.parse()
                assert_matches_type(FlowUnblockResponse, flow, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_unblock(self, async_client: AsyncMobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            with pytest.raises(ValueError, match=r"Expected a non-empty value for `flow_id` but received ''"):
                await async_client.workflows.flows.with_raw_response.unblock(
                    "",
                )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_validate_overload_1(self, async_client: AsyncMobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            flow = await async_client.workflows.flows.validate(
                actions=[
                    {
                        "action_id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                        "position": 0,
                    }
                ],
                name="x",
            )

        assert_matches_type(FlowValidateResponse, flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_validate_with_all_params_overload_1(self, async_client: AsyncMobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            flow = await async_client.workflows.flows.validate(
                actions=[
                    {
                        "action_id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                        "position": 0,
                        "children": [
                            {
                                "action_id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                                "position": 0,
                                "continue_on_error": True,
                                "key": "key",
                                "name_override": "x",
                                "overrides": {"params": {"foo": "bar"}},
                                "recording_enabled": True,
                            }
                        ],
                        "continue_on_error": True,
                        "key": "key",
                        "name_override": "x",
                        "overrides": {"params": {"foo": "bar"}},
                        "recording_enabled": True,
                    }
                ],
                name="x",
                cooldown_scope="flow",
                cooldown_seconds=0,
                delivery={
                    "destination": "mobilerun",
                    "folder": "x",
                    "recording": {"filename": "x"},
                    "screenshots": {},
                },
                description="description",
                device_ids=["182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e"],
                enabled=True,
                health_monitoring_enabled=True,
                notify_on_failure=True,
                notify_on_success=True,
                notify_webhook_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                owner_wake="final",
                recording_enabled=True,
                recording_policy={"mode": "off"},
                save_sandbox_logs=True,
                self_healing_enabled=True,
                self_healing_max_attempts=1,
                trigger_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            )

        assert_matches_type(FlowValidateResponse, flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_validate_overload_1(self, async_client: AsyncMobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            response = await async_client.workflows.flows.with_raw_response.validate(
                actions=[
                    {
                        "action_id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                        "position": 0,
                    }
                ],
                name="x",
            )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        flow = await response.parse()
        assert_matches_type(FlowValidateResponse, flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_validate_overload_1(self, async_client: AsyncMobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            async with async_client.workflows.flows.with_streaming_response.validate(
                actions=[
                    {
                        "action_id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                        "position": 0,
                    }
                ],
                name="x",
            ) as response:
                assert not response.is_closed
                assert response.http_request.headers.get("X-Stainless-Lang") == "python"

                flow = await response.parse()
                assert_matches_type(FlowValidateResponse, flow, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_validate_overload_2(self, async_client: AsyncMobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            flow = await async_client.workflows.flows.validate(
                draft={
                    "actions": [
                        {
                            "catalog_entry_id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                            "name": "name",
                            "position": 0,
                            "role": "role",
                        }
                    ],
                    "flow": {},
                    "trigger": {"foo": "bar"},
                },
            )

        assert_matches_type(FlowValidateResponse, flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_validate_with_all_params_overload_2(self, async_client: AsyncMobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            flow = await async_client.workflows.flows.validate(
                draft={
                    "actions": [
                        {
                            "catalog_entry_id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                            "name": "name",
                            "position": 0,
                            "role": "role",
                            "description": "description",
                            "params": {"foo": "bar"},
                        }
                    ],
                    "flow": {
                        "cooldown_scope": "flow",
                        "cooldown_seconds": 0,
                        "delivery": {
                            "destination": "mobilerun",
                            "folder": "x",
                            "recording": {"filename": "x"},
                            "screenshots": {},
                        },
                        "description": "description",
                        "device_ids": ["182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e"],
                        "execution_mode": "device",
                        "health_monitoring_enabled": True,
                        "name": "x",
                        "recording_policy": {"mode": "off"},
                        "self_healing_enabled": True,
                        "self_healing_max_attempts": 1,
                    },
                    "trigger": {"foo": "bar"},
                },
                agent_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                contract={
                    "deliverable": "none",
                    "execution_target": {
                        "api_key": {"full": True},
                        "function_id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                        "kind": "function",
                        "manifest_sha256": "ecc2efdd09bd231a9ad9bd2aada37aa7ccc3d38a03cc25beb6c28aa0aaa316be",
                        "sha256": "ecc2efdd09bd231a9ad9bd2aada37aa7ccc3d38a03cc25beb6c28aa0aaa316be",
                        "version": 1,
                    },
                    "integration_role": "integrationRole",
                    "meta": {
                        "flow": {
                            "health_monitoring_enabled": True,
                            "self_healing_enabled": True,
                            "self_healing_max_attempts": 1,
                            "recording_mode": "off",
                            "result_delivery": "none",
                        },
                        "sink": {
                            "type": "chat",
                            "endpoint_id": "endpointId",
                        },
                        "timezone": "timezone",
                        "trigger": {
                            "cadence": "cadence",
                            "event_type": "eventType",
                            "schedule_rule": {
                                "type": "once",
                                "date_time": "dateTime",
                                "expression": "expression",
                                "jitter": {
                                    "after_minutes": 0,
                                    "before_minutes": 0,
                                },
                                "rrule": "rrule",
                            },
                            "timezone": "timezone",
                            "type": "schedule",
                            "activation": "event",
                        },
                        "verification": "rules",
                        "cloud_actions": [
                            {
                                "method": "method",
                                "role": "role",
                            }
                        ],
                        "output_filename": "outputFilename",
                        "version": 1,
                    },
                    "producer_roles": ["string"],
                    "profile": "agent_routine",
                    "slug": "slug",
                    "upload_role": "uploadRole",
                },
                verify={
                    "device_id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                    "payload": {"foo": "bar"},
                },
            )

        assert_matches_type(FlowValidateResponse, flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_validate_overload_2(self, async_client: AsyncMobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            response = await async_client.workflows.flows.with_raw_response.validate(
                draft={
                    "actions": [
                        {
                            "catalog_entry_id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                            "name": "name",
                            "position": 0,
                            "role": "role",
                        }
                    ],
                    "flow": {},
                    "trigger": {"foo": "bar"},
                },
            )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        flow = await response.parse()
        assert_matches_type(FlowValidateResponse, flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_validate_overload_2(self, async_client: AsyncMobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            async with async_client.workflows.flows.with_streaming_response.validate(
                draft={
                    "actions": [
                        {
                            "catalog_entry_id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                            "name": "name",
                            "position": 0,
                            "role": "role",
                        }
                    ],
                    "flow": {},
                    "trigger": {"foo": "bar"},
                },
            ) as response:
                assert not response.is_closed
                assert response.http_request.headers.get("X-Stainless-Lang") == "python"

                flow = await response.parse()
                assert_matches_type(FlowValidateResponse, flow, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_validate_document(self, async_client: AsyncMobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            flow = await async_client.workflows.flows.validate_document(
                document={
                    "$schema": "https://api.mobilerun.ai/v1/flows/document-schema",
                    "name": "Save a note as a file",
                    "on": {
                        "custom": {
                            "inputs": {
                                "properties": {"text": {"type": "string"}},
                                "required": ["text"],
                                "type": "object",
                            }
                        }
                    },
                    "steps": [
                        {
                            "id": "save",
                            "uses": "files.upload",
                            "with": {
                                "content": "{{event.payload.text}}",
                                "filename": "note.txt",
                                "mimeType": "text/plain",
                            },
                        },
                        {
                            "id": "notify",
                            "uses": "webhooks.send",
                            "with": {
                                "data": {"fileId": "{{steps.save.body.fileId}}"},
                                "endpointId": "00000000-0000-0000-0000-000000000000",
                            },
                        },
                    ],
                    "version": 1,
                },
            )

        assert_matches_type(FlowValidateDocumentResponse, flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_validate_document(self, async_client: AsyncMobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            response = await async_client.workflows.flows.with_raw_response.validate_document(
                document={
                    "$schema": "https://api.mobilerun.ai/v1/flows/document-schema",
                    "name": "Save a note as a file",
                    "on": {
                        "custom": {
                            "inputs": {
                                "properties": {"text": {"type": "string"}},
                                "required": ["text"],
                                "type": "object",
                            }
                        }
                    },
                    "steps": [
                        {
                            "id": "save",
                            "uses": "files.upload",
                            "with": {
                                "content": "{{event.payload.text}}",
                                "filename": "note.txt",
                                "mimeType": "text/plain",
                            },
                        },
                        {
                            "id": "notify",
                            "uses": "webhooks.send",
                            "with": {
                                "data": {"fileId": "{{steps.save.body.fileId}}"},
                                "endpointId": "00000000-0000-0000-0000-000000000000",
                            },
                        },
                    ],
                    "version": 1,
                },
            )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        flow = await response.parse()
        assert_matches_type(FlowValidateDocumentResponse, flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_validate_document(self, async_client: AsyncMobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            async with async_client.workflows.flows.with_streaming_response.validate_document(
                document={
                    "$schema": "https://api.mobilerun.ai/v1/flows/document-schema",
                    "name": "Save a note as a file",
                    "on": {
                        "custom": {
                            "inputs": {
                                "properties": {"text": {"type": "string"}},
                                "required": ["text"],
                                "type": "object",
                            }
                        }
                    },
                    "steps": [
                        {
                            "id": "save",
                            "uses": "files.upload",
                            "with": {
                                "content": "{{event.payload.text}}",
                                "filename": "note.txt",
                                "mimeType": "text/plain",
                            },
                        },
                        {
                            "id": "notify",
                            "uses": "webhooks.send",
                            "with": {
                                "data": {"fileId": "{{steps.save.body.fileId}}"},
                                "endpointId": "00000000-0000-0000-0000-000000000000",
                            },
                        },
                    ],
                    "version": 1,
                },
            ) as response:
                assert not response.is_closed
                assert response.http_request.headers.get("X-Stainless-Lang") == "python"

                flow = await response.parse()
                assert_matches_type(FlowValidateDocumentResponse, flow, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_verify(self, async_client: AsyncMobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            flow = await async_client.workflows.flows.verify(
                flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                invocation_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            )

        assert_matches_type(FlowVerifyResponse, flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_verify_with_all_params(self, async_client: AsyncMobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            flow = await async_client.workflows.flows.verify(
                flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                invocation_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                device_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                payload={"foo": "bar"},
            )

        assert_matches_type(FlowVerifyResponse, flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_verify(self, async_client: AsyncMobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            response = await async_client.workflows.flows.with_raw_response.verify(
                flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                invocation_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        flow = await response.parse()
        assert_matches_type(FlowVerifyResponse, flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_verify(self, async_client: AsyncMobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            async with async_client.workflows.flows.with_streaming_response.verify(
                flow_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                invocation_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            ) as response:
                assert not response.is_closed
                assert response.http_request.headers.get("X-Stainless-Lang") == "python"

                flow = await response.parse()
                assert_matches_type(FlowVerifyResponse, flow, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_verify(self, async_client: AsyncMobilerun) -> None:
        with pytest.warns(DeprecationWarning):
            with pytest.raises(ValueError, match=r"Expected a non-empty value for `flow_id` but received ''"):
                await async_client.workflows.flows.with_raw_response.verify(
                    flow_id="",
                    invocation_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                )
