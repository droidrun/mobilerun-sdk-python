# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from ..._models import BaseModel

__all__ = ["FlowDeliveryOptionsResponse", "Data", "DataDestination", "DataDestinationKind", "DataDirectUploadStep"]


class DataDestinationKind(BaseModel):
    formats: List[Literal["files", "zip"]]

    kind: Literal["output", "screenshot", "recording", "log"]

    retention: List[Literal["forever", "days"]]

    storage: List[Literal["copy", "link"]]


class DataDestination(BaseModel):
    connection: Literal["connected", "not_connected", "expired", "unknown"]

    connect_key: str = FieldInfo(alias="connectKey")

    default_folder: Optional[str] = FieldInfo(alias="defaultFolder", default=None)
    """
    The folder a rule without one delivers to here, null when the destination needs
    none. Render it; do not compute it. Each run saves into
    `{folder}/runs/<runId>/`, a batch run into
    `{folder}/batches/<batchId>/runs/<runId>/`.
    """

    formats: List[Literal["files", "zip"]]
    """Formats the destination accepts."""

    icon_url: Optional[str] = FieldInfo(alias="iconUrl", default=None)

    include: List[Literal["output", "screenshot", "recording", "log"]]
    """Run artifacts the routine can deliver here.

    Render these; do not hard-code them.
    """

    key: Literal["mobilerun", "one_drive", "google_drive"]

    kinds: List[DataDestinationKind]
    """Per include kind, the packaging it can be delivered in here.

    A rule is refused when its packaging is outside the values of any kind it
    includes.
    """

    label: str

    retention: List[Literal["forever", "days"]]
    """Retention modes the destination accepts: keep forever, or for a number of days."""

    storage: List[Literal["copy", "link"]]
    """Storage modes accepted here."""


class DataDirectUploadStep(BaseModel):
    flow_action_id: str = FieldInfo(alias="flowActionId")

    name: str


class Data(BaseModel):
    can_deliver_recording: bool = FieldInfo(alias="canDeliverRecording")

    destinations: List[DataDestination]
    """Delivery destinations in their canonical order."""

    direct_upload_step: Optional[DataDirectUploadStep] = FieldInfo(alias="directUploadStep", default=None)

    has_files_upload: bool = FieldInfo(alias="hasFilesUpload")

    recording_mode: Literal["off", "flow", "selected_steps"] = FieldInfo(alias="recordingMode")


class FlowDeliveryOptionsResponse(BaseModel):
    data: Data
