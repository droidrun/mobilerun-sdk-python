# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from .._models import BaseModel

__all__ = ["TaskRunResponse"]


class TaskRunResponse(BaseModel):
    id: str
    """The ID of the task"""

    status: Literal["prepared", "queued", "created", "running", "cancelling", "completed", "failed", "cancelled"]
    """The status of the task (queued or created)"""

    stream_url: Optional[str] = FieldInfo(alias="streamUrl", default=None)
    """The URL of the stream (null when queued).

    Deprecated: build the stream viewer from deviceId and a stream token from POST
    /v1/identity/stream-keys (SDK: streamTokens.create).
    """
