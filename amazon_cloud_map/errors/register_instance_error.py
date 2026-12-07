from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

RegisterInstanceErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _RegisterInstanceError:
    def map(self, status_code: int, content: bytes) -> RegisterInstanceErrorBody:
        match status_code:
            case 400 | 404 | 409:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


register_instance_error_mapper: Final[ErrorMapper[RegisterInstanceErrorBody]] = _RegisterInstanceError()
