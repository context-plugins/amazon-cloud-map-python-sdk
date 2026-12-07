from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusUpdateInstanceCustomHealthStatusRequest(str, Enum):
    """The new status of the instance, HEALTHY or UNHEALTHY."""

    HEALTHY = "HEALTHY"
    UNHEALTHY = "UNHEALTHY"

    __str__ = str.__str__


StatusUpdateInstanceCustomHealthStatusRequestOrStr: TypeAlias = Annotated[
    StatusUpdateInstanceCustomHealthStatusRequest | str,
    open_enum_validator(StatusUpdateInstanceCustomHealthStatusRequest),
]
