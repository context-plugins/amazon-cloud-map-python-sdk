from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListOperations(str, Enum):
    ROUTE53_AUTO_NAMING_V20170314_LIST_OPERATIONS = "Route53AutoNaming_v20170314.ListOperations"

    __str__ = str.__str__


XAmzTargetListOperationsOrStr: TypeAlias = Annotated[
    XAmzTargetListOperations | str, open_enum_validator(XAmzTargetListOperations)
]
