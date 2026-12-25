# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing_extensions import Literal

from ..._models import BaseModel

__all__ = ["BatchScheduleCronRule"]


class BatchScheduleCronRule(BaseModel):
    id: str

    expression: str

    type: Literal["cron"]
