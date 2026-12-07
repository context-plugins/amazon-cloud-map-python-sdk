from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreatePublicDnsNamespace(str, Enum):
    ROUTE53_AUTO_NAMING_V20170314_CREATE_PUBLIC_DNS_NAMESPACE = "Route53AutoNaming_v20170314.CreatePublicDnsNamespace"

    __str__ = str.__str__


XAmzTargetCreatePublicDnsNamespaceOrStr: TypeAlias = Annotated[
    XAmzTargetCreatePublicDnsNamespace | str, open_enum_validator(XAmzTargetCreatePublicDnsNamespace)
]
