from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListNamespacesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListNamespacesError:
    def map(self, status_code: int, content: bytes) -> ListNamespacesErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_namespaces_error_mapper: Final[ErrorMapper[ListNamespacesErrorBody]] = _ListNamespacesError()
