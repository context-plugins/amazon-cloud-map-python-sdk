from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreatePublicDnsNamespaceErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreatePublicDnsNamespaceError:
    def map(self, status_code: int, content: bytes) -> CreatePublicDnsNamespaceErrorBody:
        match status_code:
            case 400 | 409:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_public_dns_namespace_error_mapper: Final[
    ErrorMapper[CreatePublicDnsNamespaceErrorBody]
] = _CreatePublicDnsNamespaceError()
