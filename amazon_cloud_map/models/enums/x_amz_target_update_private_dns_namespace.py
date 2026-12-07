from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdatePrivateDnsNamespace(str, Enum):
    ROUTE53_AUTO_NAMING_V20170314_UPDATE_PRIVATE_DNS_NAMESPACE = "Route53AutoNaming_v20170314.UpdatePrivateDnsNamespace"

    __str__ = str.__str__


XAmzTargetUpdatePrivateDnsNamespaceOrStr: TypeAlias = Annotated[
    XAmzTargetUpdatePrivateDnsNamespace | str, open_enum_validator(XAmzTargetUpdatePrivateDnsNamespace)
]
