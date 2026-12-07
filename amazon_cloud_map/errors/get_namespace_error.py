from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetNamespaceErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetNamespaceError:
    def map(self, status_code: int, content: bytes) -> GetNamespaceErrorBody:
        match status_code:
            case 400 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_namespace_error_mapper: Final[ErrorMapper[GetNamespaceErrorBody]] = _GetNamespaceError()
