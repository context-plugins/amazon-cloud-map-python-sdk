from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.type_aws_cloud_map_services_api import TypeAwsCloudMapServicesApiOrStr


class DnsRecord(SdkBaseModel):
    type_: TypeAwsCloudMapServicesApiOrStr = Field(alias="Type")
    """The type of the resource, which indicates the type of value that Route 53 returns in response to DNS queries. You
    can specify values for Type in the following combinations: A AAAA A and AAAA SRV CNAME If you want Cloud Map to
    create a Route 53 alias record when you register an instance, specify A or AAAA for Type. You specify other
    settings, such as the IP address for A and AAAA records, when you register an instance. For more information, see
    RegisterInstance. The following values are supported: A Route 53 returns the IP address of the resource in IPv4
    format, such as 192.0.2.44. AAAA Route 5"""

    ttl: int = Field(alias="TTL")
    """The amount of time, in seconds, that you want DNS resolvers to cache the settings for this record. Alias records
    don't include a TTL because Route 53 uses the TTL for the Amazon Web Services resource that an alias record routes
    traffic to. If you include the AWS_ALIAS_DNS_NAME attribute when you submit a RegisterInstance request, the TTL
    value is ignored. Always specify a TTL for the service; you can use a service to register instances that create
    either alias or non-alias records."""


class DnsRecordDict(TypedDict):
    type_: TypeAwsCloudMapServicesApiOrStr
    ttl: int
