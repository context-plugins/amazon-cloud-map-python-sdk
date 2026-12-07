from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreatePrivateDnsNamespaceErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreatePrivateDnsNamespaceError:
    def map(self, status_code: int, content: bytes) -> CreatePrivateDnsNamespaceErrorBody:
        match status_code:
            case 400 | 409:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_private_dns_namespace_error_mapper: Final[
    ErrorMapper[CreatePrivateDnsNamespaceErrorBody]
] = _CreatePrivateDnsNamespaceError()
