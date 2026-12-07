from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .private_dns_properties_mutable_change import (
    PrivateDnsPropertiesMutableChange,
    PrivateDnsPropertiesMutableChangeDict,
)


class PrivateDnsNamespacePropertiesChange(SdkBaseModel):
    dns_properties: PrivateDnsPropertiesMutableChange = Field(alias="DnsProperties")


class PrivateDnsNamespacePropertiesChangeDict(TypedDict):
    dns_properties: PrivateDnsPropertiesMutableChangeDict
