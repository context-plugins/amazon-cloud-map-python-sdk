from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListTagsForResource(str, Enum):
    ROUTE53_AUTO_NAMING_V20170314_LIST_TAGS_FOR_RESOURCE = "Route53AutoNaming_v20170314.ListTagsForResource"

    __str__ = str.__str__


XAmzTargetListTagsForResourceOrStr: TypeAlias = Annotated[
    XAmzTargetListTagsForResource | str, open_enum_validator(XAmzTargetListTagsForResource)
]
