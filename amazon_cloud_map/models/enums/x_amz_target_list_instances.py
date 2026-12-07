from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListInstances(str, Enum):
    ROUTE53_AUTO_NAMING_V20170314_LIST_INSTANCES = "Route53AutoNaming_v20170314.ListInstances"

    __str__ = str.__str__


XAmzTargetListInstancesOrStr: TypeAlias = Annotated[
    XAmzTargetListInstances | str, open_enum_validator(XAmzTargetListInstances)
]
