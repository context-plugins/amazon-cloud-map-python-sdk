from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetServiceAttributes(str, Enum):
    ROUTE53_AUTO_NAMING_V20170314_GET_SERVICE_ATTRIBUTES = "Route53AutoNaming_v20170314.GetServiceAttributes"

    __str__ = str.__str__


XAmzTargetGetServiceAttributesOrStr: TypeAlias = Annotated[
    XAmzTargetGetServiceAttributes | str, open_enum_validator(XAmzTargetGetServiceAttributes)
]
