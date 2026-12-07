from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusOperation(str, Enum):
    """The status of the operation. Values include the following: SUBMITTED This is the initial state that occurs
    immediately after you submit a request. PENDING Cloud Map is performing the operation. SUCCESS The operation
    succeeded. FAIL The operation failed. For the failure reason, see ErrorMessage."""

    SUBMITTED = "SUBMITTED"
    PENDING = "PENDING"
    SUCCESS = "SUCCESS"
    FAIL = "FAIL"

    __str__ = str.__str__


StatusOperationOrStr: TypeAlias = Annotated[StatusOperation | str, open_enum_validator(StatusOperation)]
