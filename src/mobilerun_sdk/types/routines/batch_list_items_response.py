# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional

from ..._models import BaseModel
from .batch_item import BatchItem
from .batch_item_result import BatchItemResult
from ..shared.pagination import Pagination

__all__ = ["BatchListItemsResponse", "Item"]


class Item(BatchItem):
    result: Optional[BatchItemResult] = None


class BatchListItemsResponse(BaseModel):
    items: List[Item]

    pagination: Pagination
