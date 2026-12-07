from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateHttpNamespace(str, Enum):
    ROUTE53_AUTO_NAMING_V20170314_UPDATE_HTTP_NAMESPACE = "Route53AutoNaming_v20170314.UpdateHttpNamespace"

    __str__ = str.__str__


XAmzTargetUpdateHttpNamespaceOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateHttpNamespace | str, open_enum_validator(XAmzTargetUpdateHttpNamespace)
]
