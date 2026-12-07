from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .public_dns_namespace_properties_change import (
    PublicDnsNamespacePropertiesChange,
    PublicDnsNamespacePropertiesChangeDict,
)


class PublicDnsNamespaceChange(SdkBaseModel):
    description: Optional[str] = Field(default=UNSET, alias="Description")
    """An updated description for the public DNS namespace."""

    properties: Optional[PublicDnsNamespacePropertiesChange] = Field(default=UNSET, alias="Properties")


class PublicDnsNamespaceChangeDict(TypedDict):
    description: NotRequired[str]
    properties: NotRequired[PublicDnsNamespacePropertiesChangeDict]
