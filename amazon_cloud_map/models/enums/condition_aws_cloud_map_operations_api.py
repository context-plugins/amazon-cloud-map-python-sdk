from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ConditionAwsCloudMapOperationsApi(str, Enum):
    """The operator that you want to use to determine whether an operation matches the specified value. Valid values for
    condition include: EQ: When you specify EQ for the condition, you can specify only one value. EQ is supported for
    NAMESPACE_ID, SERVICE_ID, STATUS, and TYPE. EQ is the default condition and can be omitted. IN: When you specify IN
    for the condition, you can specify a list of one or more values. IN is supported for STATUS and TYPE. An operation
    must match one of the specified values to be returned in the response. BETWEEN: Specify a start date and an end date
    in Unix date/time format"""

    EQ = "EQ"
    IN = "IN"
    BETWEEN = "BETWEEN"
    BEGINS_WITH = "BEGINS_WITH"

    __str__ = str.__str__


ConditionAwsCloudMapOperationsApiOrStr: TypeAlias = Annotated[
    ConditionAwsCloudMapOperationsApi | str, open_enum_validator(ConditionAwsCloudMapOperationsApi)
]
