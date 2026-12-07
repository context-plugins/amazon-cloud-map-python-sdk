from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDiscoverInstancesRevision(str, Enum):
    ROUTE53_AUTO_NAMING_V20170314_DISCOVER_INSTANCES_REVISION = "Route53AutoNaming_v20170314.DiscoverInstancesRevision"

    __str__ = str.__str__


XAmzTargetDiscoverInstancesRevisionOrStr: TypeAlias = Annotated[
    XAmzTargetDiscoverInstancesRevision | str, open_enum_validator(XAmzTargetDiscoverInstancesRevision)
]
