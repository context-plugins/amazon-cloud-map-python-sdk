from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .public_dns_properties_mutable_change import PublicDnsPropertiesMutableChange, PublicDnsPropertiesMutableChangeDict


class PublicDnsNamespacePropertiesChange(SdkBaseModel):
    dns_properties: PublicDnsPropertiesMutableChange = Field(alias="DnsProperties")


class PublicDnsNamespacePropertiesChangeDict(TypedDict):
    dns_properties: PublicDnsPropertiesMutableChangeDict
