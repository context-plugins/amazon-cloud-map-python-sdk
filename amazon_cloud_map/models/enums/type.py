from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Type(str, Enum):
    """The type of the namespace. The methods for discovering instances depends on the value that you specify: HTTP
    Instances can be discovered only programmatically, using the Cloud Map DiscoverInstances API. DNS_PUBLIC Instances
    can be discovered using public DNS queries and using the DiscoverInstances API. DNS_PRIVATE Instances can be
    discovered using DNS queries in VPCs and using the DiscoverInstances API."""

    DNS_PUBLIC = "DNS_PUBLIC"
    DNS_PRIVATE = "DNS_PRIVATE"
    HTTP = "HTTP"

    __str__ = str.__str__


TypeOrStr: TypeAlias = Annotated[Type | str, open_enum_validator(Type)]
