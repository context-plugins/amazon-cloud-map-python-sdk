from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetOperation(str, Enum):
    ROUTE53_AUTO_NAMING_V20170314_GET_OPERATION = "Route53AutoNaming_v20170314.GetOperation"

    __str__ = str.__str__


XAmzTargetGetOperationOrStr: TypeAlias = Annotated[
    XAmzTargetGetOperation | str, open_enum_validator(XAmzTargetGetOperation)
]
