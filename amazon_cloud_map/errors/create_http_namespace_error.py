from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateHttpNamespaceErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateHttpNamespaceError:
    def map(self, status_code: int, content: bytes) -> CreateHttpNamespaceErrorBody:
        match status_code:
            case 400 | 409:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_http_namespace_error_mapper: Final[ErrorMapper[CreateHttpNamespaceErrorBody]] = _CreateHttpNamespaceError()
