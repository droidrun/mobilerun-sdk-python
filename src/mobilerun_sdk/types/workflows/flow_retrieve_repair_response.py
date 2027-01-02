# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional
from datetime import datetime
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from ..._models import BaseModel

__all__ = ["FlowRetrieveRepairResponse", "Data", "DataVerdict"]


class DataVerdict(BaseModel):
    outcome: Literal["ok", "flaky", "broken"]

    summary: str

    reason: Optional[str] = None


class Data(BaseModel):
    id: str

    agent_id: Optional[str] = FieldInfo(alias="agentId", default=None)

    agent_run_id: Optional[str] = FieldInfo(alias="agentRunId", default=None)

    attempt: int

    canary_run_id: Optional[str] = FieldInfo(alias="canaryRunId", default=None)

    candidate_slug: Optional[str] = FieldInfo(alias="candidateSlug", default=None)

    candidate_version: Optional[int] = FieldInfo(alias="candidateVersion", default=None)

    chat_session_id: Optional[str] = FieldInfo(alias="chatSessionId", default=None)

    created_at: Optional[datetime] = FieldInfo(alias="createdAt", default=None)

    device_id: Optional[str] = FieldInfo(alias="deviceId", default=None)

    episode: int

    error: Optional[str] = None

    failed_step_index: int = FieldInfo(alias="failedStepIndex")

    failed_version: Optional[int] = FieldInfo(alias="failedVersion", default=None)

    finished_at: Optional[datetime] = FieldInfo(alias="finishedAt", default=None)

    flow_id: str = FieldInfo(alias="flowId")

    flow_status: Literal["healthy", "failing", "blocked"] = FieldInfo(alias="flowStatus")

    function_id: Optional[str] = FieldInfo(alias="functionId", default=None)

    max_attempts: int = FieldInfo(alias="maxAttempts")

    original_slug: Optional[str] = FieldInfo(alias="originalSlug", default=None)

    publication_revision: Optional[int] = FieldInfo(alias="publicationRevision", default=None)

    published_version: Optional[int] = FieldInfo(alias="publishedVersion", default=None)

    source_execution_id: str = FieldInfo(alias="sourceExecutionId")

    started_at: Optional[datetime] = FieldInfo(alias="startedAt", default=None)

    status: Literal["pending", "running", "canary", "promoting", "repaired", "failed", "escalated"]

    target_kind: Literal["script", "function"] = FieldInfo(alias="targetKind")

    terminal: bool

    updated_at: Optional[datetime] = FieldInfo(alias="updatedAt", default=None)

    verdict: Optional[DataVerdict] = None


class FlowRetrieveRepairResponse(BaseModel):
    data: Data
