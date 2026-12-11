# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List

from .batch import Batch
from ..._models import BaseModel
from ..shared.pagination import Pagination

__all__ = ["BatchListResponse"]


class BatchListResponse(BaseModel):
    items: List[Batch]

    pagination: Pagination
