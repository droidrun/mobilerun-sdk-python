# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Dict, List, Optional

from pydantic import Field as FieldInfo

from ..._models import BaseModel
from .batch_schedule_summary import BatchScheduleSummary

__all__ = ["BatchSchedule", "BatchScheduleBatchTemplate", "BatchScheduleBatchTemplateItem"]


class BatchScheduleBatchTemplateItem(BaseModel):
    payload: Optional[Dict[str, object]] = None
    """For schedule flows, payload fields override stored inputs for this run only.

    Other stored fields are kept.
    """


class BatchScheduleBatchTemplate(BaseModel):
    items: List[BatchScheduleBatchTemplateItem]
    """The work items.

    Item `index` is the position in this list; each payload is validated like the
    payload of Run now.
    """

    active_deadline_seconds: Optional[int] = FieldInfo(alias="activeDeadlineSeconds", default=None)
    """Running time after which the batch fails.

    The clock starts at the first start and restarts on resume. Unlimited when
    omitted or null.
    """

    backoff_limit_per_item: Optional[int] = FieldInfo(alias="backoffLimitPerItem", default=None)
    """Retries per failed item. Defaults to 0."""

    device_ids: Optional[List[str]] = FieldInfo(alias="deviceIds", default=None)
    """The phone pool. Defaults to the devices bound to the flow."""

    max_failed_items: Optional[int] = FieldInfo(alias="maxFailedItems", default=None)
    """
    The batch fails once more items than this have failed (0 stops at the first
    failed item). Unlimited when omitted or null.
    """

    parallelism: Optional[int] = None
    """Items running at once, 1 to the pool size. Defaults to the pool size."""


class BatchSchedule(BatchScheduleSummary):
    batch_template: BatchScheduleBatchTemplate = FieldInfo(alias="batchTemplate")
