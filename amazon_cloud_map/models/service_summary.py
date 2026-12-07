from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .dns_config import DnsConfig, DnsConfigDict
from .enums.type_http import TypeHttpOrStr
from .health_check_config import HealthCheckConfig, HealthCheckConfigDict
from .health_check_custom_config import HealthCheckCustomConfig, HealthCheckCustomConfigDict


class ServiceSummary(SdkBaseModel):
    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The ID that Cloud Map assigned to the service when you created it."""

    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The Amazon Resource Name (ARN) that Cloud Map assigns to the service when you create it."""

    resource_owner: Optional[str] = Field(default=UNSET, alias="ResourceOwner")
    """The ID of the Amazon Web Services account that created the namespace with which the service is associated. If
    this isn't your account ID, it is the ID of the account that shared the namespace with your account. For more
    information about shared namespaces, see Cross-account Cloud Map namespace sharing in the Cloud Map Developer
    Guide."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the service."""

    type_: Optional[TypeHttpOrStr] = Field(default=UNSET, alias="Type")
    """Describes the systems that can be used to discover the service instances. DNS_HTTP The service instances can be
    discovered using either DNS queries or the DiscoverInstances API operation. HTTP The service instances can only be
    discovered using the DiscoverInstances API operation. DNS Reserved."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description that you specify when you create the service."""

    instance_count: Optional[int] = Field(default=UNSET, alias="InstanceCount")
    """The number of instances that are currently associated with the service. Instances that were previously associated
    with the service but that are deleted aren't included in the count. The count might not reflect pending
    registrations and deregistrations."""

    dns_config: Optional[DnsConfig] = Field(default=UNSET, alias="DnsConfig")
    health_check_config: Optional[HealthCheckConfig] = Field(default=UNSET, alias="HealthCheckConfig")
    health_check_custom_config: Optional[HealthCheckCustomConfig] = Field(
        default=UNSET, alias="HealthCheckCustomConfig"
    )
    create_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreateDate")
    """The date and time that the service was created."""

    created_by_account: Optional[str] = Field(default=UNSET, alias="CreatedByAccount")
    """The ID of the Amazon Web Services account that created the service. If this isn't your account ID, it is the
    account ID of the namespace owner or of another account with which the namespace has been shared. For more
    information about shared namespaces, see Cross-account Cloud Map namespace sharing in the Cloud Map Developer
    Guide."""


class ServiceSummaryDict(TypedDict):
    id: NotRequired[str]
    arn: NotRequired[str]
    resource_owner: NotRequired[str]
    name: NotRequired[str]
    type_: NotRequired[TypeHttpOrStr]
    description: NotRequired[str]
    instance_count: NotRequired[int]
    dns_config: NotRequired[DnsConfigDict]
    health_check_config: NotRequired[HealthCheckConfigDict]
    health_check_custom_config: NotRequired[HealthCheckCustomConfigDict]
    create_date: NotRequired[RFC3339DateTime]
    created_by_account: NotRequired[str]
