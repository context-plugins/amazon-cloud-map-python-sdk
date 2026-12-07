from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTarget(str, Enum):
    ROUTE53_AUTO_NAMING_V20170314_DEREGISTER_INSTANCE = "Route53AutoNaming_v20170314.DeregisterInstance"

    __str__ = str.__str__


XAmzTargetOrStr: TypeAlias = Annotated[XAmzTarget | str, open_enum_validator(XAmzTarget)]
