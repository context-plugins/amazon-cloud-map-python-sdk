from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .private_dns_properties_mutable import PrivateDnsPropertiesMutable, PrivateDnsPropertiesMutableDict


class PrivateDnsNamespaceProperties(SdkBaseModel):
    dns_properties: PrivateDnsPropertiesMutable = Field(alias="DnsProperties")


class PrivateDnsNamespacePropertiesDict(TypedDict):
    dns_properties: PrivateDnsPropertiesMutableDict
