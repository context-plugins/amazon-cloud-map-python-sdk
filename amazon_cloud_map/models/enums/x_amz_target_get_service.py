from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetService(str, Enum):
    ROUTE53_AUTO_NAMING_V20170314_GET_SERVICE = "Route53AutoNaming_v20170314.GetService"

    __str__ = str.__str__


XAmzTargetGetServiceOrStr: TypeAlias = Annotated[XAmzTargetGetService | str, open_enum_validator(XAmzTargetGetService)]
