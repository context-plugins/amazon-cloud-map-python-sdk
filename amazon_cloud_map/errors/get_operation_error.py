from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetOperationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetOperationError:
    def map(self, status_code: int, content: bytes) -> GetOperationErrorBody:
        match status_code:
            case 400 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_operation_error_mapper: Final[ErrorMapper[GetOperationErrorBody]] = _GetOperationError()
