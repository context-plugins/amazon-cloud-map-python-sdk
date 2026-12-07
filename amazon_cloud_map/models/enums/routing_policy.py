from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RoutingPolicy(str, Enum):
    """The routing policy that you want to apply to all Route 53 DNS records that Cloud Map creates when you register an
    instance and specify this service. If you want to use this service to register instances that create alias records,
    specify WEIGHTED for the routing policy. You can specify the following values: MULTIVALUE If you define a health
    check for the service and the health check is healthy, Route 53 returns the applicable value for up to eight
    instances. For example, suppose that the service includes configurations for one A record and a health check. You
    use the service to register 10 ins"""

    MULTIVALUE = "MULTIVALUE"
    WEIGHTED = "WEIGHTED"

    __str__ = str.__str__


RoutingPolicyOrStr: TypeAlias = Annotated[RoutingPolicy | str, open_enum_validator(RoutingPolicy)]
