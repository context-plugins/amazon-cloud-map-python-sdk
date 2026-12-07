from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .dns_record import DnsRecord, DnsRecordDict
from .enums.routing_policy import RoutingPolicyOrStr


class DnsConfig(SdkBaseModel):
    namespace_id: Optional[str] = Field(default=UNSET, alias="NamespaceId")
    """Use NamespaceId in Service instead. The ID of the namespace to use for DNS configuration."""

    routing_policy: Optional[RoutingPolicyOrStr] = Field(default=UNSET, alias="RoutingPolicy")
    """The routing policy that you want to apply to all Route 53 DNS records that Cloud Map creates when you register an
    instance and specify this service. If you want to use this service to register instances that create alias records,
    specify WEIGHTED for the routing policy. You can specify the following values: MULTIVALUE If you define a health
    check for the service and the health check is healthy, Route 53 returns the applicable value for up to eight
    instances. For example, suppose that the service includes configurations for one A record and a health check. You
    use the service to register 10 ins"""

    dns_records: list[DnsRecord] = Field(alias="DnsRecords")
    """An array that contains one DnsRecord object for each Route 53 DNS record that you want Cloud Map to create when
    you register an instance. The record type of a service specified in a DnsRecord object can't be updated. To change a
    record type, you need to delete the service and recreate it with a new DnsConfig."""


class DnsConfigDict(TypedDict):
    namespace_id: NotRequired[str]
    routing_policy: NotRequired[RoutingPolicyOrStr]
    dns_records: list[DnsRecordDict]
