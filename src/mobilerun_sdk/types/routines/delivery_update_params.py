# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List, Union, Optional
from typing_extensions import Literal, Required, Annotated, TypeAlias, TypedDict

from ..._utils import PropertyInfo

__all__ = ["DeliveryUpdateParams", "Retention", "RetentionDays"]


class DeliveryUpdateParams(TypedDict, total=False):
    destination: Optional[Literal["mobilerun", "one_drive", "google_drive"]]

    folder: Optional[str]

    formats: List[Literal["files", "zip"]]

    include: List[Literal["output", "screenshot", "recording", "log"]]

    recording_filename: Annotated[Optional[str], PropertyInfo(alias="recordingFilename")]

    retention: Retention

    storage: Literal["copy", "link"]


class RetentionDays(TypedDict, total=False):
    days: Required[int]


Retention: TypeAlias = Union[Literal["forever"], RetentionDays]
