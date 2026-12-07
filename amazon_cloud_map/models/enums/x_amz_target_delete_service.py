from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteService(str, Enum):
    ROUTE53_AUTO_NAMING_V20170314_DELETE_SERVICE = "Route53AutoNaming_v20170314.DeleteService"

    __str__ = str.__str__


XAmzTargetDeleteServiceOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteService | str, open_enum_validator(XAmzTargetDeleteService)
]
