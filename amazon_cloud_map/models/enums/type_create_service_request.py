from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeCreateServiceRequest(str, Enum):
    """If present, specifies that the service instances are only discoverable using the DiscoverInstances API operation.
    No DNS records is registered for the service instances. The only valid value is HTTP."""

    HTTP = "HTTP"

    __str__ = str.__str__


TypeCreateServiceRequestOrStr: TypeAlias = Annotated[
    TypeCreateServiceRequest | str, open_enum_validator(TypeCreateServiceRequest)
]
