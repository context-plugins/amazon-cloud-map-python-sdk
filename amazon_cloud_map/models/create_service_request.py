from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .dns_config import DnsConfig, DnsConfigDict
from .enums.type_create_service_request import TypeCreateServiceRequestOrStr
from .health_check_config import HealthCheckConfig, HealthCheckConfigDict
from .health_check_custom_config import HealthCheckCustomConfig, HealthCheckCustomConfigDict
from .tag_model import TagModel, TagModelDict


class CreateServiceRequest(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name that you want to assign to the service. Do not include sensitive information in the name if the
    namespace is discoverable by public DNS queries. If you want Cloud Map to create an SRV record when you register an
    instance and you're using a system that requires a specific SRV format, such as HAProxy, specify the following for
    Name: Start the name with an underscore (_), such as _exampleservice. End the name with ._protocol, such as ._tcp.
    When you register an instance, Cloud Map creates an SRV record and assigns a name to the record by concatenating the
    service name and the namespace n"""

    namespace_id: Optional[str] = Field(default=UNSET, alias="NamespaceId")
    """The ID or Amazon Resource Name (ARN) of the namespace that you want to use to create the service. For namespaces
    shared with your Amazon Web Services account, specify the namespace ARN. For more information about shared
    namespaces, see Cross-account Cloud Map namespace sharing in the Cloud Map Developer Guide."""

    creator_request_id: Optional[str] = Field(default=UNSET, alias="CreatorRequestId")
    """A unique string that identifies the request and that allows failed CreateService requests to be retried without
    the risk of running the operation twice. CreatorRequestId can be any unique string (for example, a
    date/timestamp)."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description for the service."""

    dns_config: Optional[DnsConfig] = Field(default=UNSET, alias="DnsConfig")
    health_check_config: Optional[HealthCheckConfig] = Field(default=UNSET, alias="HealthCheckConfig")
    health_check_custom_config: Optional[HealthCheckCustomConfig] = Field(
        default=UNSET, alias="HealthCheckCustomConfig"
    )
    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags to add to the service. Each tag consists of a key and an optional value that you define. Tags keys can
    be up to 128 characters in length, and tag values can be up to 256 characters in length."""

    type_: Optional[TypeCreateServiceRequestOrStr] = Field(default=UNSET, alias="Type")
    """If present, specifies that the service instances are only discoverable using the DiscoverInstances API operation.
    No DNS records is registered for the service instances. The only valid value is HTTP."""


class CreateServiceRequestDict(TypedDict):
    name: str
    namespace_id: NotRequired[str]
    creator_request_id: NotRequired[str]
    description: NotRequired[str]
    dns_config: NotRequired[DnsConfigDict]
    health_check_config: NotRequired[HealthCheckConfigDict]
    health_check_custom_config: NotRequired[HealthCheckCustomConfigDict]
    tags: NotRequired[list[TagModelDict]]
    type_: NotRequired[TypeCreateServiceRequestOrStr]
