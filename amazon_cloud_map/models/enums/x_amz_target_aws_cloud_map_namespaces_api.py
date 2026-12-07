from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsCloudMapNamespacesApi(str, Enum):
    ROUTE53_AUTO_NAMING_V20170314_DELETE_NAMESPACE = "Route53AutoNaming_v20170314.DeleteNamespace"

    __str__ = str.__str__


XAmzTargetAwsCloudMapNamespacesApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsCloudMapNamespacesApi | str, open_enum_validator(XAmzTargetAwsCloudMapNamespacesApi)
]
