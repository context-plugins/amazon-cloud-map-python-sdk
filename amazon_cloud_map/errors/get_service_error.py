from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetServiceErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetServiceError:
    def map(self, status_code: int, content: bytes) -> GetServiceErrorBody:
        match status_code:
            case 400 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_service_error_mapper: Final[ErrorMapper[GetServiceErrorBody]] = _GetServiceError()
