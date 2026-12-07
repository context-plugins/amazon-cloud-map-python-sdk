from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreatePrivateDnsNamespace(str, Enum):
    ROUTE53_AUTO_NAMING_V20170314_CREATE_PRIVATE_DNS_NAMESPACE = "Route53AutoNaming_v20170314.CreatePrivateDnsNamespace"

    __str__ = str.__str__


XAmzTargetCreatePrivateDnsNamespaceOrStr: TypeAlias = Annotated[
    XAmzTargetCreatePrivateDnsNamespace | str, open_enum_validator(XAmzTargetCreatePrivateDnsNamespace)
]
