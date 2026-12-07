from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeHttp(str, Enum):
    """Describes the systems that can be used to discover the service instances. DNS_HTTP The service instances can be
    discovered using either DNS queries or the DiscoverInstances API operation. HTTP The service instances can only be
    discovered using the DiscoverInstances API operation. DNS Reserved."""

    HTTP = "HTTP"
    DNS_HTTP = "DNS_HTTP"
    DNS = "DNS"

    __str__ = str.__str__


TypeHttpOrStr: TypeAlias = Annotated[TypeHttp | str, open_enum_validator(TypeHttp)]
