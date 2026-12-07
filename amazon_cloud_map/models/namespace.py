from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.type import TypeOrStr
from .namespace_properties import NamespaceProperties, NamespacePropertiesDict


class Namespace(SdkBaseModel):
    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The ID of a namespace."""

    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The Amazon Resource Name (ARN) that Cloud Map assigns to the namespace when you create it."""

    resource_owner: Optional[str] = Field(default=UNSET, alias="ResourceOwner")
    """The ID of the Amazon Web Services account that created the namespace. If this isn't your account ID, it's the ID
    of the account that shared the namespace with your account. For more information about shared namespaces, see
    Cross-account Cloud Map namespace sharing in the Cloud Map Developer Guide."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the namespace, such as example.com."""

    type_: Optional[TypeOrStr] = Field(default=UNSET, alias="Type")
    """The type of the namespace. The methods for discovering instances depends on the value that you specify: HTTP
    Instances can be discovered only programmatically, using the Cloud Map DiscoverInstances API. DNS_PUBLIC Instances
    can be discovered using public DNS queries and using the DiscoverInstances API. DNS_PRIVATE Instances can be
    discovered using DNS queries in VPCs and using the DiscoverInstances API."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description that you specify for the namespace when you create it."""

    service_count: Optional[int] = Field(default=UNSET, alias="ServiceCount")
    """The number of services that are associated with the namespace."""

    properties: Optional[NamespaceProperties] = Field(default=UNSET, alias="Properties")
    create_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreateDate")
    """The date that the namespace was created, in Unix date/time format and Coordinated Universal Time (UTC). The value
    of CreateDate is accurate to milliseconds. For example, the value 1516925490.087 represents Friday, January 26, 2018
    12:11:30.087 AM."""

    creator_request_id: Optional[str] = Field(default=UNSET, alias="CreatorRequestId")
    """A unique string that identifies the request and that allows failed requests to be retried without the risk of
    running an operation twice."""


class NamespaceDict(TypedDict):
    id: NotRequired[str]
    arn: NotRequired[str]
    resource_owner: NotRequired[str]
    name: NotRequired[str]
    type_: NotRequired[TypeOrStr]
    description: NotRequired[str]
    service_count: NotRequired[int]
    properties: NotRequired[NamespacePropertiesDict]
    create_date: NotRequired[RFC3339DateTime]
    creator_request_id: NotRequired[str]
