from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdatePrivateDnsNamespaceErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdatePrivateDnsNamespaceError:
    def map(self, status_code: int, content: bytes) -> UpdatePrivateDnsNamespaceErrorBody:
        match status_code:
            case 400 | 404 | 409:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_private_dns_namespace_error_mapper: Final[
    ErrorMapper[UpdatePrivateDnsNamespaceErrorBody]
] = _UpdatePrivateDnsNamespaceError()
