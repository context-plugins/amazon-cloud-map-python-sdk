from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsCloudMapServicesApi(str, Enum):
    ROUTE53_AUTO_NAMING_V20170314_CREATE_SERVICE = "Route53AutoNaming_v20170314.CreateService"

    __str__ = str.__str__


XAmzTargetAwsCloudMapServicesApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsCloudMapServicesApi | str, open_enum_validator(XAmzTargetAwsCloudMapServicesApi)
]
