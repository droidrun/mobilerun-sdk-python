# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from tests.utils import assert_matches_type
from mobilerun_sdk import Mobilerun, AsyncMobilerun
from mobilerun_sdk.types.routines import (
    DocumentCreateResponse,
    DocumentSchemaResponse,
    DocumentReplaceResponse,
    DocumentRetrieveResponse,
    DocumentValidateResponse,
)

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestDocument:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create(self, client: Mobilerun) -> None:
        document = client.routines.document.create(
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
        assert_matches_type(DocumentCreateResponse, document, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_create(self, client: Mobilerun) -> None:
        response = client.routines.document.with_raw_response.create(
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
        document = response.parse()
        assert_matches_type(DocumentCreateResponse, document, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_create(self, client: Mobilerun) -> None:
        with client.routines.document.with_streaming_response.create(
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

            document = response.parse()
            assert_matches_type(DocumentCreateResponse, document, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_retrieve(self, client: Mobilerun) -> None:
        document = client.routines.document.retrieve(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert_matches_type(DocumentRetrieveResponse, document, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_retrieve(self, client: Mobilerun) -> None:
        response = client.routines.document.with_raw_response.retrieve(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        document = response.parse()
        assert_matches_type(DocumentRetrieveResponse, document, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_retrieve(self, client: Mobilerun) -> None:
        with client.routines.document.with_streaming_response.retrieve(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            document = response.parse()
            assert_matches_type(DocumentRetrieveResponse, document, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_retrieve(self, client: Mobilerun) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `flow_id` but received ''"):
            client.routines.document.with_raw_response.retrieve(
                "",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_replace(self, client: Mobilerun) -> None:
        document = client.routines.document.replace(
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
        assert_matches_type(DocumentReplaceResponse, document, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_replace(self, client: Mobilerun) -> None:
        response = client.routines.document.with_raw_response.replace(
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
        document = response.parse()
        assert_matches_type(DocumentReplaceResponse, document, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_replace(self, client: Mobilerun) -> None:
        with client.routines.document.with_streaming_response.replace(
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

            document = response.parse()
            assert_matches_type(DocumentReplaceResponse, document, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_replace(self, client: Mobilerun) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `flow_id` but received ''"):
            client.routines.document.with_raw_response.replace(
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
    def test_method_schema(self, client: Mobilerun) -> None:
        document = client.routines.document.schema()
        assert_matches_type(DocumentSchemaResponse, document, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_schema_with_all_params(self, client: Mobilerun) -> None:
        document = client.routines.document.schema(
            profile="agent_routine",
        )
        assert_matches_type(DocumentSchemaResponse, document, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_schema(self, client: Mobilerun) -> None:
        response = client.routines.document.with_raw_response.schema()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        document = response.parse()
        assert_matches_type(DocumentSchemaResponse, document, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_schema(self, client: Mobilerun) -> None:
        with client.routines.document.with_streaming_response.schema() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            document = response.parse()
            assert_matches_type(DocumentSchemaResponse, document, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_validate(self, client: Mobilerun) -> None:
        document = client.routines.document.validate(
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
        assert_matches_type(DocumentValidateResponse, document, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_validate(self, client: Mobilerun) -> None:
        response = client.routines.document.with_raw_response.validate(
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
        document = response.parse()
        assert_matches_type(DocumentValidateResponse, document, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_validate(self, client: Mobilerun) -> None:
        with client.routines.document.with_streaming_response.validate(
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

            document = response.parse()
            assert_matches_type(DocumentValidateResponse, document, path=["response"])

        assert cast(Any, response.is_closed) is True


class TestAsyncDocument:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create(self, async_client: AsyncMobilerun) -> None:
        document = await async_client.routines.document.create(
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
        assert_matches_type(DocumentCreateResponse, document, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_create(self, async_client: AsyncMobilerun) -> None:
        response = await async_client.routines.document.with_raw_response.create(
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
        document = await response.parse()
        assert_matches_type(DocumentCreateResponse, document, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_create(self, async_client: AsyncMobilerun) -> None:
        async with async_client.routines.document.with_streaming_response.create(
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

            document = await response.parse()
            assert_matches_type(DocumentCreateResponse, document, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_retrieve(self, async_client: AsyncMobilerun) -> None:
        document = await async_client.routines.document.retrieve(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert_matches_type(DocumentRetrieveResponse, document, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_retrieve(self, async_client: AsyncMobilerun) -> None:
        response = await async_client.routines.document.with_raw_response.retrieve(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        document = await response.parse()
        assert_matches_type(DocumentRetrieveResponse, document, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_retrieve(self, async_client: AsyncMobilerun) -> None:
        async with async_client.routines.document.with_streaming_response.retrieve(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            document = await response.parse()
            assert_matches_type(DocumentRetrieveResponse, document, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_retrieve(self, async_client: AsyncMobilerun) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `flow_id` but received ''"):
            await async_client.routines.document.with_raw_response.retrieve(
                "",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_replace(self, async_client: AsyncMobilerun) -> None:
        document = await async_client.routines.document.replace(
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
        assert_matches_type(DocumentReplaceResponse, document, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_replace(self, async_client: AsyncMobilerun) -> None:
        response = await async_client.routines.document.with_raw_response.replace(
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
        document = await response.parse()
        assert_matches_type(DocumentReplaceResponse, document, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_replace(self, async_client: AsyncMobilerun) -> None:
        async with async_client.routines.document.with_streaming_response.replace(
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

            document = await response.parse()
            assert_matches_type(DocumentReplaceResponse, document, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_replace(self, async_client: AsyncMobilerun) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `flow_id` but received ''"):
            await async_client.routines.document.with_raw_response.replace(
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
    async def test_method_schema(self, async_client: AsyncMobilerun) -> None:
        document = await async_client.routines.document.schema()
        assert_matches_type(DocumentSchemaResponse, document, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_schema_with_all_params(self, async_client: AsyncMobilerun) -> None:
        document = await async_client.routines.document.schema(
            profile="agent_routine",
        )
        assert_matches_type(DocumentSchemaResponse, document, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_schema(self, async_client: AsyncMobilerun) -> None:
        response = await async_client.routines.document.with_raw_response.schema()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        document = await response.parse()
        assert_matches_type(DocumentSchemaResponse, document, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_schema(self, async_client: AsyncMobilerun) -> None:
        async with async_client.routines.document.with_streaming_response.schema() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            document = await response.parse()
            assert_matches_type(DocumentSchemaResponse, document, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_validate(self, async_client: AsyncMobilerun) -> None:
        document = await async_client.routines.document.validate(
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
        assert_matches_type(DocumentValidateResponse, document, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_validate(self, async_client: AsyncMobilerun) -> None:
        response = await async_client.routines.document.with_raw_response.validate(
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
        document = await response.parse()
        assert_matches_type(DocumentValidateResponse, document, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_validate(self, async_client: AsyncMobilerun) -> None:
        async with async_client.routines.document.with_streaming_response.validate(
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

            document = await response.parse()
            assert_matches_type(DocumentValidateResponse, document, path=["response"])

        assert cast(Any, response.is_closed) is True
