# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional
from typing_extensions import Literal

from ..._models import BaseModel

__all__ = ["ProxyQuotaResponse"]


class ProxyQuotaResponse(BaseModel):
    """Whether a proxy can take new connections, and why not."""

    reason: Optional[Literal["TRAFFIC_EXHAUSTED", "BALANCE_UNAVAILABLE"]] = None
    """`TRAFFIC_EXHAUSTED`: the prepaid traffic is used up (`usable` is false).

    `BALANCE_UNAVAILABLE`: the balance cannot be read yet; the proxy is reported
    usable. `null`: nothing to report.
    """

    usable: bool
    """False only when the prepaid traffic balance is known to be used up."""
