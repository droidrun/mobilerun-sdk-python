# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, Annotated, TypedDict

from ..._utils import PropertyInfo

__all__ = ["PackageListParams"]


class PackageListParams(TypedDict, total=False):
    credential_name: Annotated[str, PropertyInfo(alias="credentialName")]

    field_type: Annotated[
        Literal[
            "email",
            "username",
            "password",
            "api_token",
            "phone_number",
            "two_factor_secret",
            "backup_codes",
            "cc_number",
            "cc_exp",
            "cc_csc",
            "cc_name",
        ],
        PropertyInfo(alias="fieldType"),
    ]
    """Requires credentialName. Missing fields return []."""

    values: Literal["true", "false"]
    """Set false to omit field values."""
