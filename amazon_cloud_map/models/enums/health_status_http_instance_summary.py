from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class HealthStatusHttpInstanceSummary(str, Enum):
    """If you configured health checking in the service, the current health status of the service instance."""

    HEALTHY = "HEALTHY"
    UNHEALTHY = "UNHEALTHY"
    UNKNOWN = "UNKNOWN"

    __str__ = str.__str__


HealthStatusHttpInstanceSummaryOrStr: TypeAlias = Annotated[
    HealthStatusHttpInstanceSummary | str, open_enum_validator(HealthStatusHttpInstanceSummary)
]
