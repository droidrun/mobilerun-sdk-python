# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Annotated, TypedDict

from .._utils import PropertyInfo

__all__ = ["RoutineFileDeleteManyParams"]


class RoutineFileDeleteManyParams(TypedDict, total=False):
    execution_id: Annotated[str, PropertyInfo(alias="executionId")]
    """Delete the files saved by this run.

    Send exactly one of `folder` or `executionId`.
    """

    folder: str
    """Delete the files of this exact folder.

    Send exactly one of `folder` or `executionId`.
    """
