# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, Annotated, TypedDict

from .._utils import PropertyInfo

__all__ = ["FileListParams"]


class FileListParams(TypedDict, total=False):
    attached_id: Annotated[str, PropertyInfo(alias="attachedId")]

    attached_type: Annotated[str, PropertyInfo(alias="attachedType")]

    billable: Literal["true", "false"]
    """
    true: only Files whose purpose bills storage (gifted imports of such purposes
    included); false: only Files of purposes that never bill. Absent: every purpose.
    """

    cursor: str

    limit: int

    purpose: Literal[
        "agent_file",
        "routine_file",
        "routine_screenshot",
        "routine_recording_video",
        "app_package",
        "app_icon",
        "store_screenshot",
        "device_recording_video",
        "device_recording_trajectory",
        "device_screenshot",
        "agent_screenshot",
        "task_screenshot",
        "task_ui_state",
        "task_gif",
        "sandbox_script",
        "sandbox_run_output",
        "sandbox_run_log",
        "stream_feedback",
    ]

    status: Literal["pending", "ready", "deleting", "deleted"]
    """Without status, deleted and deleting files are omitted."""
