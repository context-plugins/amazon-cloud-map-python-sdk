from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListOperationsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListOperationsError:
    def map(self, status_code: int, content: bytes) -> ListOperationsErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_operations_error_mapper: Final[ErrorMapper[ListOperationsErrorBody]] = _ListOperationsError()
