from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .private_dns_namespace_properties import PrivateDnsNamespaceProperties, PrivateDnsNamespacePropertiesDict
from .tag_model import TagModel, TagModelDict


class CreatePrivateDnsNamespaceRequest(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name that you want to assign to this namespace. When you create a private DNS namespace, Cloud Map
    automatically creates an Amazon Route 53 private hosted zone that has the same name as the namespace."""

    creator_request_id: Optional[str] = Field(default=UNSET, alias="CreatorRequestId")
    """A unique string that identifies the request and that allows failed CreatePrivateDnsNamespace requests to be
    retried without the risk of running the operation twice. CreatorRequestId can be any unique string (for example, a
    date/timestamp)."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description for the namespace."""

    vpc: str = Field(alias="Vpc")
    """The ID of the Amazon VPC that you want to associate the namespace with."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags to add to the namespace. Each tag consists of a key and an optional value that you define. Tags keys can
    be up to 128 characters in length, and tag values can be up to 256 characters in length."""

    properties: Optional[PrivateDnsNamespaceProperties] = Field(default=UNSET, alias="Properties")


class CreatePrivateDnsNamespaceRequestDict(TypedDict):
    name: str
    creator_request_id: NotRequired[str]
    description: NotRequired[str]
    vpc: str
    tags: NotRequired[list[TagModelDict]]
    properties: NotRequired[PrivateDnsNamespacePropertiesDict]
