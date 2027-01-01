# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, Annotated, TypedDict

from .._utils import PropertyInfo

__all__ = ["CredentialRetrieveFieldParams"]


class CredentialRetrieveFieldParams(TypedDict, total=False):
    credential_id: Required[Annotated[str, PropertyInfo(alias="credentialId")]]

    app: Required[str]
    """The app package in the foreground (e.g.

    com.example.app). The value is only returned for a credential stored under this
    app or in all_apps.
    """
