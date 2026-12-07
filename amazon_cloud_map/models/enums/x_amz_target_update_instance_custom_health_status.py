from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateInstanceCustomHealthStatus(str, Enum):
    ROUTE53_AUTO_NAMING_V20170314_UPDATE_INSTANCE_CUSTOM_HEALTH_STATUS = "Route53AutoNaming_v20170314.UpdateInstanceCustomHealthStatus"

    __str__ = str.__str__


XAmzTargetUpdateInstanceCustomHealthStatusOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateInstanceCustomHealthStatus | str, open_enum_validator(XAmzTargetUpdateInstanceCustomHealthStatus)
]
