from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .soa import Soa, SoaDict


class DnsProperties(SdkBaseModel):
    hosted_zone_id: Optional[str] = Field(default=UNSET, alias="HostedZoneId")
    """The ID for the Route 53 hosted zone that Cloud Map creates when you create a namespace."""

    soa: Optional[Soa] = Field(default=UNSET, alias="SOA")


class DnsPropertiesDict(TypedDict):
    hosted_zone_id: NotRequired[str]
    soa: NotRequired[SoaDict]
