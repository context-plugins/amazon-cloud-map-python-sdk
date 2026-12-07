from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ServiceAttributes(SdkBaseModel):
    service_arn: Optional[str] = Field(default=UNSET, alias="ServiceArn")
    """The ARN of the service that the attributes are associated with."""

    resource_owner: Optional[str] = Field(default=UNSET, alias="ResourceOwner")
    """The ID of the Amazon Web Services account that created the namespace with which the service is associated. If
    this isn't your account ID, it is the ID of the account that shared the namespace with your account. For more
    information about shared namespaces, see Cross-account Cloud Map namespace sharing in the Cloud Map Developer
    Guide."""

    attributes: Optional[dict[str, str]] = Field(default=UNSET, alias="Attributes")
    """A string map that contains the following information for the service that you specify in ServiceArn: The
    attributes that apply to the service. For each attribute, the applicable value. You can specify a total of 30
    attributes."""


class ServiceAttributesDict(TypedDict):
    service_arn: NotRequired[str]
    resource_owner: NotRequired[str]
    attributes: NotRequired[dict[str, str]]
