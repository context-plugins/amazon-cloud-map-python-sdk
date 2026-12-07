from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateHttpNamespace(str, Enum):
    ROUTE53_AUTO_NAMING_V20170314_CREATE_HTTP_NAMESPACE = "Route53AutoNaming_v20170314.CreateHttpNamespace"

    __str__ = str.__str__


XAmzTargetCreateHttpNamespaceOrStr: TypeAlias = Annotated[
    XAmzTargetCreateHttpNamespace | str, open_enum_validator(XAmzTargetCreateHttpNamespace)
]
