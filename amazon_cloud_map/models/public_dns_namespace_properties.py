from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .public_dns_properties_mutable import PublicDnsPropertiesMutable, PublicDnsPropertiesMutableDict


class PublicDnsNamespaceProperties(SdkBaseModel):
    dns_properties: PublicDnsPropertiesMutable = Field(alias="DnsProperties")


class PublicDnsNamespacePropertiesDict(TypedDict):
    dns_properties: PublicDnsPropertiesMutableDict
