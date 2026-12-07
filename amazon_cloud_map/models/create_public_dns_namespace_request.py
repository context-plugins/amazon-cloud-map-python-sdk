from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .public_dns_namespace_properties import PublicDnsNamespaceProperties, PublicDnsNamespacePropertiesDict
from .tag_model import TagModel, TagModelDict


class CreatePublicDnsNamespaceRequest(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name that you want to assign to this namespace. Do not include sensitive information in the name. The name is
    publicly available using DNS queries."""

    creator_request_id: Optional[str] = Field(default=UNSET, alias="CreatorRequestId")
    """A unique string that identifies the request and that allows failed CreatePublicDnsNamespace requests to be
    retried without the risk of running the operation twice. CreatorRequestId can be any unique string (for example, a
    date/timestamp)."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description for the namespace."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags to add to the namespace. Each tag consists of a key and an optional value that you define. Tags keys can
    be up to 128 characters in length, and tag values can be up to 256 characters in length."""

    properties: Optional[PublicDnsNamespaceProperties] = Field(default=UNSET, alias="Properties")


class CreatePublicDnsNamespaceRequestDict(TypedDict):
    name: str
    creator_request_id: NotRequired[str]
    description: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
    properties: NotRequired[PublicDnsNamespacePropertiesDict]
