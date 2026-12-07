from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Instance(SdkBaseModel):
    id: str = Field(alias="Id")
    """An identifier that you want to associate with the instance. Note the following: If the service that's specified
    by ServiceId includes settings for an SRV record, the value of InstanceId is automatically included as part of the
    value for the SRV record. For more information, see DnsRecord > Type. You can use this value to update an existing
    instance. To register a new instance, you must specify a value that's unique among instances that you register by
    using the same service. If you specify an existing InstanceId and ServiceId, Cloud Map updates the existing DNS
    records. If there's also an exis"""

    creator_request_id: Optional[str] = Field(default=UNSET, alias="CreatorRequestId")
    """A unique string that identifies the request and that allows failed RegisterInstance requests to be retried
    without the risk of executing the operation twice. You must use a unique CreatorRequestId string every time you
    submit a RegisterInstance request if you're registering additional instances for the same namespace and service.
    CreatorRequestId can be any unique string (for example, a date/time stamp)."""

    attributes: Optional[dict[str, str]] = Field(default=UNSET, alias="Attributes")
    """A string map that contains the following information for the service that you specify in ServiceId: The
    attributes that apply to the records that are defined in the service. For each attribute, the applicable value. Do
    not include sensitive information in the attributes if the namespace is discoverable by public DNS queries.
    Supported attribute keys include the following: AWS_ALIAS_DNS_NAME If you want Cloud Map to create a Route 53 alias
    record that routes traffic to an Elastic Load Balancing load balancer, specify the DNS name that's associated with
    the load balancer. For information about h"""

    created_by_account: Optional[str] = Field(default=UNSET, alias="CreatedByAccount")
    """The ID of the Amazon Web Services account that registered the instance. If this isn't your account ID, it's the
    ID of the account that shared the namespace with your account or the ID of another account with which the namespace
    has been shared. For more information about shared namespaces, see Cross-account Cloud Map namespace sharing in the
    Cloud Map Developer Guide."""


class InstanceDict(TypedDict):
    id: str
    creator_request_id: NotRequired[str]
    attributes: NotRequired[dict[str, str]]
    created_by_account: NotRequired[str]
