from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeregisterInstanceErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeregisterInstanceError:
    def map(self, status_code: int, content: bytes) -> DeregisterInstanceErrorBody:
        match status_code:
            case 400 | 404 | 409:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


deregister_instance_error_mapper: Final[ErrorMapper[DeregisterInstanceErrorBody]] = _DeregisterInstanceError()
