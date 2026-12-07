from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.type_namespace_summary import TypeNamespaceSummaryOrStr
from .namespace_properties import NamespaceProperties, NamespacePropertiesDict


class NamespaceSummary(SdkBaseModel):
    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The ID of the namespace."""

    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The Amazon Resource Name (ARN) that Cloud Map assigns to the namespace when you create it."""

    resource_owner: Optional[str] = Field(default=UNSET, alias="ResourceOwner")
    """The ID of the Amazon Web Services account that created the namespace. If this isn't your account ID, it's the ID
    of the account that shared the namespace with your account. For more information about shared namespaces, see
    Cross-account Cloud Map namespace sharing in the Cloud Map Developer Guide."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the namespace. When you create a namespace, Cloud Map automatically creates a Route 53 hosted zone
    that has the same name as the namespace."""

    type_: Optional[TypeNamespaceSummaryOrStr] = Field(default=UNSET, alias="Type")
    """The type of the namespace, either public or private."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description for the namespace."""

    service_count: Optional[int] = Field(default=UNSET, alias="ServiceCount")
    """The number of services that were created using the namespace."""

    properties: Optional[NamespaceProperties] = Field(default=UNSET, alias="Properties")
    create_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreateDate")
    """The date and time that the namespace was created."""


class NamespaceSummaryDict(TypedDict):
    id: NotRequired[str]
    arn: NotRequired[str]
    resource_owner: NotRequired[str]
    name: NotRequired[str]
    type_: NotRequired[TypeNamespaceSummaryOrStr]
    description: NotRequired[str]
    service_count: NotRequired[int]
    properties: NotRequired[NamespacePropertiesDict]
    create_date: NotRequired[RFC3339DateTime]
