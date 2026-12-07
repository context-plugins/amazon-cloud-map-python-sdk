from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class HealthStatus(str, Enum):
    """The health status of the instances that you want to discover. This parameter is ignored for services that don't
    have a health check configured, and all instances are returned. HEALTHY Returns healthy instances. UNHEALTHY Returns
    unhealthy instances. ALL Returns all instances. HEALTHY_OR_ELSE_ALL Returns healthy instances, unless none are
    reporting a healthy state. In that case, return all instances. This is also called failing open."""

    HEALTHY = "HEALTHY"
    UNHEALTHY = "UNHEALTHY"
    ALL = "ALL"
    HEALTHY_OR_ELSE_ALL = "HEALTHY_OR_ELSE_ALL"

    __str__ = str.__str__


HealthStatusOrStr: TypeAlias = Annotated[HealthStatus | str, open_enum_validator(HealthStatus)]
