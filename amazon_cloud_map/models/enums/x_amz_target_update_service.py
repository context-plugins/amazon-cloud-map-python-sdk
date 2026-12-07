from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateService(str, Enum):
    ROUTE53_AUTO_NAMING_V20170314_UPDATE_SERVICE = "Route53AutoNaming_v20170314.UpdateService"

    __str__ = str.__str__


XAmzTargetUpdateServiceOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateService | str, open_enum_validator(XAmzTargetUpdateService)
]
