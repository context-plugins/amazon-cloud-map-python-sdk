from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListServices(str, Enum):
    ROUTE53_AUTO_NAMING_V20170314_LIST_SERVICES = "Route53AutoNaming_v20170314.ListServices"

    __str__ = str.__str__


XAmzTargetListServicesOrStr: TypeAlias = Annotated[
    XAmzTargetListServices | str, open_enum_validator(XAmzTargetListServices)
]
