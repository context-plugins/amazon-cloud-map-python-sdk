from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeNamespaceSummary(str, Enum):
    """The type of the namespace, either public or private."""

    DNS_PUBLIC = "DNS_PUBLIC"
    DNS_PRIVATE = "DNS_PRIVATE"
    HTTP = "HTTP"

    __str__ = str.__str__


TypeNamespaceSummaryOrStr: TypeAlias = Annotated[TypeNamespaceSummary | str, open_enum_validator(TypeNamespaceSummary)]
