# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from .batch import Batch
from ..._models import BaseModel

__all__ = ["BatchCancelResponse"]


class BatchCancelResponse(BaseModel):
    data: Batch
