from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateInstanceCustomHealthStatusErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateInstanceCustomHealthStatusError:
    def map(self, status_code: int, content: bytes) -> UpdateInstanceCustomHealthStatusErrorBody:
        match status_code:
            case 400 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_instance_custom_health_status_error_mapper: Final[
    ErrorMapper[UpdateInstanceCustomHealthStatusErrorBody]
] = _UpdateInstanceCustomHealthStatusError()
