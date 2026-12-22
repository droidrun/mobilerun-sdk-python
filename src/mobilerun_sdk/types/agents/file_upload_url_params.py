# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, Required, Annotated, TypedDict

from ..._utils import PropertyInfo

__all__ = ["FileUploadURLParams"]


class FileUploadURLParams(TypedDict, total=False):
    filename: Required[str]

    mime_type: Required[Annotated[str, PropertyInfo(alias="mimeType")]]

    size_bytes: Required[Annotated[int, PropertyInfo(alias="sizeBytes")]]

    chat_session_id: Annotated[str, PropertyInfo(alias="chatSessionId")]

    zone: Literal["user", "skills"]
