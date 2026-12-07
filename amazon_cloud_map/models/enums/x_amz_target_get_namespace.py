from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetNamespace(str, Enum):
    ROUTE53_AUTO_NAMING_V20170314_GET_NAMESPACE = "Route53AutoNaming_v20170314.GetNamespace"

    __str__ = str.__str__


XAmzTargetGetNamespaceOrStr: TypeAlias = Annotated[
    XAmzTargetGetNamespace | str, open_enum_validator(XAmzTargetGetNamespace)
]
