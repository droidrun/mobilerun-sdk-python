# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from ..._models import BaseModel

__all__ = ["BatchCounts"]


class BatchCounts(BaseModel):
    active: int

    cancelled: int

    failed: int

    pending: int

    succeeded: int

    total: int
