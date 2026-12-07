from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetInstanceErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetInstanceError:
    def map(self, status_code: int, content: bytes) -> GetInstanceErrorBody:
        match status_code:
            case 400 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_instance_error_mapper: Final[ErrorMapper[GetInstanceErrorBody]] = _GetInstanceError()
