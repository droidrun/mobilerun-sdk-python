# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from .batch import Batch
from ..._models import BaseModel

__all__ = ["BatchUpdateResponse"]


class BatchUpdateResponse(BaseModel):
    data: Batch
