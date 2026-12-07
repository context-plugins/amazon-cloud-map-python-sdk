from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateHttpNamespaceErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateHttpNamespaceError:
    def map(self, status_code: int, content: bytes) -> UpdateHttpNamespaceErrorBody:
        match status_code:
            case 400 | 404 | 409:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_http_namespace_error_mapper: Final[ErrorMapper[UpdateHttpNamespaceErrorBody]] = _UpdateHttpNamespaceError()
