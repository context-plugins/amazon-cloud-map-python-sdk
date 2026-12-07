from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .dns_properties import DnsProperties, DnsPropertiesDict
from .http_properties import HttpProperties, HttpPropertiesDict


class NamespaceProperties(SdkBaseModel):
    dns_properties: Optional[DnsProperties] = Field(default=UNSET, alias="DnsProperties")
    http_properties: Optional[HttpProperties] = Field(default=UNSET, alias="HttpProperties")


class NamespacePropertiesDict(TypedDict):
    dns_properties: NotRequired[DnsPropertiesDict]
    http_properties: NotRequired[HttpPropertiesDict]
