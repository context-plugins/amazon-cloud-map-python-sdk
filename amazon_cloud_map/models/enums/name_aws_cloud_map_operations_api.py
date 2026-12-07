from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NameAwsCloudMapOperationsApi(str, Enum):
    """Specify the operations that you want to get: NAMESPACE_ID: Gets operations related to specified namespaces.
    SERVICE_ID: Gets operations related to specified services. STATUS: Gets operations based on the status of the
    operations: SUBMITTED, PENDING, SUCCEED, or FAIL. TYPE: Gets specified types of operation. UPDATE_DATE: Gets
    operations that changed status during a specified date/time range."""

    NAMESPACE_ID = "NAMESPACE_ID"
    SERVICE_ID = "SERVICE_ID"
    STATUS = "STATUS"
    TYPE = "TYPE"
    UPDATE_DATE = "UPDATE_DATE"

    __str__ = str.__str__


NameAwsCloudMapOperationsApiOrStr: TypeAlias = Annotated[
    NameAwsCloudMapOperationsApi | str, open_enum_validator(NameAwsCloudMapOperationsApi)
]
