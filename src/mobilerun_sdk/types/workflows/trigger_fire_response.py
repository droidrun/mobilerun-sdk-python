# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional

from pydantic import Field as FieldInfo

from ..._models import BaseModel

__all__ = ["TriggerFireResponse"]


class TriggerFireResponse(BaseModel):
    deduplicated: bool
    """
    True when at least one attached flow was skipped because it already had an
    execution for this (flow, invocationId). Only ever true when the request carried
    an `Idempotency-Key`.
    """

    enqueued_count: int = FieldInfo(alias="enqueuedCount")
    """Number of flow executions enqueued.

    May be 0 if no flows are attached to this trigger, if all attached flows are
    currently in cooldown, if every attached flow was blocked, or if every attached
    flow was deduplicated.
    """

    invocation_id: str = FieldInfo(alias="invocationId")
    """
    Unique ID for this fire invocation (derived from the `Idempotency-Key` header
    when one is sent, otherwise generated).
    """

    blocked_flow_count: Optional[int] = FieldInfo(alias="blockedFlowCount", default=None)
    """Distinct routines excluded because they were blocked at admission.

    Present only when positive; counts routines, not devices.
    """
