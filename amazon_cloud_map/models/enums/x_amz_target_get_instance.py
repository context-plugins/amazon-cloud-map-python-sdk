from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetInstance(str, Enum):
    ROUTE53_AUTO_NAMING_V20170314_GET_INSTANCE = "Route53AutoNaming_v20170314.GetInstance"

    __str__ = str.__str__


XAmzTargetGetInstanceOrStr: TypeAlias = Annotated[
    XAmzTargetGetInstance | str, open_enum_validator(XAmzTargetGetInstance)
]
