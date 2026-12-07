from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .private_dns_namespace_properties_change import (
    PrivateDnsNamespacePropertiesChange,
    PrivateDnsNamespacePropertiesChangeDict,
)


class PrivateDnsNamespaceChange(SdkBaseModel):
    description: Optional[str] = Field(default=UNSET, alias="Description")
    """An updated description for the private DNS namespace."""

    properties: Optional[PrivateDnsNamespacePropertiesChange] = Field(default=UNSET, alias="Properties")


class PrivateDnsNamespaceChangeDict(TypedDict):
    description: NotRequired[str]
    properties: NotRequired[PrivateDnsNamespacePropertiesChangeDict]
