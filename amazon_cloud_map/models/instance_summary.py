from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InstanceSummary(SdkBaseModel):
    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The ID for an instance that you created by using a specified service."""

    attributes: Optional[dict[str, str]] = Field(default=UNSET, alias="Attributes")
    """A string map that contains the following information: The attributes that are associated with the instance. For
    each attribute, the applicable value. Supported attribute keys include the following: AWS_ALIAS_DNS_NAME For an
    alias record that routes traffic to an Elastic Load Balancing load balancer, the DNS name that's associated with the
    load balancer. AWS_EC2_INSTANCE_ID (HTTP namespaces only) The Amazon EC2 instance ID for the instance. When the
    AWS_EC2_INSTANCE_ID attribute is specified, then the AWS_INSTANCE_IPV4 attribute contains the primary private IPv4
    address. AWS_INIT_HEALTH_STATUS"""

    created_by_account: Optional[str] = Field(default=UNSET, alias="CreatedByAccount")
    """The ID of the Amazon Web Services account that registered the instance. If this isn't your account ID, it's the
    ID of the account that shared the namespace with your account or the ID of another account with which the namespace
    has been shared. For more information about shared namespaces, see Cross-account Cloud Map namespace sharing in the
    Cloud Map Developer Guide."""


class InstanceSummaryDict(TypedDict):
    id: NotRequired[str]
    attributes: NotRequired[dict[str, str]]
    created_by_account: NotRequired[str]
