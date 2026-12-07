from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdatePublicDnsNamespace(str, Enum):
    ROUTE53_AUTO_NAMING_V20170314_UPDATE_PUBLIC_DNS_NAMESPACE = "Route53AutoNaming_v20170314.UpdatePublicDnsNamespace"

    __str__ = str.__str__


XAmzTargetUpdatePublicDnsNamespaceOrStr: TypeAlias = Annotated[
    XAmzTargetUpdatePublicDnsNamespace | str, open_enum_validator(XAmzTargetUpdatePublicDnsNamespace)
]
