from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdatePublicDnsNamespaceErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdatePublicDnsNamespaceError:
    def map(self, status_code: int, content: bytes) -> UpdatePublicDnsNamespaceErrorBody:
        match status_code:
            case 400 | 404 | 409:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_public_dns_namespace_error_mapper: Final[
    ErrorMapper[UpdatePublicDnsNamespaceErrorBody]
] = _UpdatePublicDnsNamespaceError()
