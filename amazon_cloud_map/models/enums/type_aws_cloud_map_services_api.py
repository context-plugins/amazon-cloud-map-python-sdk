from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeAwsCloudMapServicesApi(str, Enum):
    """The type of the resource, which indicates the type of value that Route 53 returns in response to DNS queries. You
    can specify values for Type in the following combinations: A AAAA A and AAAA SRV CNAME If you want Cloud Map to
    create a Route 53 alias record when you register an instance, specify A or AAAA for Type. You specify other
    settings, such as the IP address for A and AAAA records, when you register an instance. For more information, see
    RegisterInstance. The following values are supported: A Route 53 returns the IP address of the resource in IPv4
    format, such as 192.0.2.44. AAAA Route 5"""

    SRV = "SRV"
    A = "A"
    AAAA = "AAAA"
    CNAME = "CNAME"

    __str__ = str.__str__


TypeAwsCloudMapServicesApiOrStr: TypeAlias = Annotated[
    TypeAwsCloudMapServicesApi | str, open_enum_validator(TypeAwsCloudMapServicesApi)
]
