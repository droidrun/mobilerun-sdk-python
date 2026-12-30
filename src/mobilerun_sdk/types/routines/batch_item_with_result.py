# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional

from .batch_item import BatchItem
from .batch_item_result import BatchItemResult

__all__ = ["BatchItemWithResult"]


class BatchItemWithResult(BatchItem):
    result: Optional[BatchItemResult] = None
