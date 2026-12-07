from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListNamespaces(str, Enum):
    ROUTE53_AUTO_NAMING_V20170314_LIST_NAMESPACES = "Route53AutoNaming_v20170314.ListNamespaces"

    __str__ = str.__str__


XAmzTargetListNamespacesOrStr: TypeAlias = Annotated[
    XAmzTargetListNamespaces | str, open_enum_validator(XAmzTargetListNamespaces)
]
