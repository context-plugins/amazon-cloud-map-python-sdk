from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsCloudMapServiceAttributeApi(str, Enum):
    ROUTE53_AUTO_NAMING_V20170314_DELETE_SERVICE_ATTRIBUTES = "Route53AutoNaming_v20170314.DeleteServiceAttributes"

    __str__ = str.__str__


XAmzTargetAwsCloudMapServiceAttributeApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsCloudMapServiceAttributeApi | str, open_enum_validator(XAmzTargetAwsCloudMapServiceAttributeApi)
]
