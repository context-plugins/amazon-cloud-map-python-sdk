from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ConditionAwsCloudMapServicesApi(str, Enum):
    """The operator that you want to use to determine whether a service is returned by ListServices. Valid values for
    Condition include the following: EQ: When you specify EQ, specify one value. EQ is the default condition and can be
    omitted."""

    EQ = "EQ"
    IN = "IN"
    BETWEEN = "BETWEEN"
    BEGINS_WITH = "BEGINS_WITH"

    __str__ = str.__str__


ConditionAwsCloudMapServicesApiOrStr: TypeAlias = Annotated[
    ConditionAwsCloudMapServicesApi | str, open_enum_validator(ConditionAwsCloudMapServicesApi)
]
