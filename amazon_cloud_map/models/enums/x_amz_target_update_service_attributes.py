from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateServiceAttributes(str, Enum):
    ROUTE53_AUTO_NAMING_V20170314_UPDATE_SERVICE_ATTRIBUTES = "Route53AutoNaming_v20170314.UpdateServiceAttributes"

    __str__ = str.__str__


XAmzTargetUpdateServiceAttributesOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateServiceAttributes | str, open_enum_validator(XAmzTargetUpdateServiceAttributes)
]
