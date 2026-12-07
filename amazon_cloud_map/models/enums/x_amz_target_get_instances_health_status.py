from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetInstancesHealthStatus(str, Enum):
    ROUTE53_AUTO_NAMING_V20170314_GET_INSTANCES_HEALTH_STATUS = "Route53AutoNaming_v20170314.GetInstancesHealthStatus"

    __str__ = str.__str__


XAmzTargetGetInstancesHealthStatusOrStr: TypeAlias = Annotated[
    XAmzTargetGetInstancesHealthStatus | str, open_enum_validator(XAmzTargetGetInstancesHealthStatus)
]
