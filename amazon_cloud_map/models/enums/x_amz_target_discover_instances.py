from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDiscoverInstances(str, Enum):
    ROUTE53_AUTO_NAMING_V20170314_DISCOVER_INSTANCES = "Route53AutoNaming_v20170314.DiscoverInstances"

    __str__ = str.__str__


XAmzTargetDiscoverInstancesOrStr: TypeAlias = Annotated[
    XAmzTargetDiscoverInstances | str, open_enum_validator(XAmzTargetDiscoverInstances)
]
