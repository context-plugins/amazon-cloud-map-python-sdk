from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetRegisterInstance(str, Enum):
    ROUTE53_AUTO_NAMING_V20170314_REGISTER_INSTANCE = "Route53AutoNaming_v20170314.RegisterInstance"

    __str__ = str.__str__


XAmzTargetRegisterInstanceOrStr: TypeAlias = Annotated[
    XAmzTargetRegisterInstance | str, open_enum_validator(XAmzTargetRegisterInstance)
]
