# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Union, Optional
from typing_extensions import Literal, TypeAlias

from pydantic import Field as FieldInfo

from ..._models import BaseModel

__all__ = ["DeliveryRetrieveResponse", "Data", "DataRetention", "DataRetentionDays"]


class DataRetentionDays(BaseModel):
    days: int


DataRetention: TypeAlias = Union[Literal["forever"], DataRetentionDays]


class Data(BaseModel):
    default_folder: Optional[str] = FieldInfo(alias="defaultFolder", default=None)
    """
    The folder a run delivers to while `folder` is null, null when the destination
    needs none. Each run saves into `{folder}/runs/<runId>/`, a batch run into
    `{folder}/batches/<batchId>/runs/<runId>/`.
    """

    destination: Literal["mobilerun", "one_drive", "google_drive"]

    folder: Optional[str] = None
    """Absolute destination folder, null when none is set.

    May use the {{meta.<name>}} and {{event.payload.<field>}} placeholders of the
    flow delivery folder.
    """

    formats: List[Literal["files", "zip"]]

    include: List[Literal["output", "screenshot", "recording", "log"]]
    """
    Run artifacts to deliver: files.upload outputs, screenshots, recording and run
    log.
    """

    recording_filename: Optional[str] = FieldInfo(alias="recordingFilename", default=None)

    retention: DataRetention
    """\"forever", or {"days": N} for a copy kept in Mobilerun files."""

    storage: Literal["copy", "link"]


class DeliveryRetrieveResponse(BaseModel):
    data: Optional[Data] = None
