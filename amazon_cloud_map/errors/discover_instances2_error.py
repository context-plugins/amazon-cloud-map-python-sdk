from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DiscoverInstances2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DiscoverInstances2Error:
    def map(self, status_code: int, content: bytes) -> DiscoverInstances2ErrorBody:
        match status_code:
            case 400 | 404 | 429:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


discover_instances2_error_mapper: Final[ErrorMapper[DiscoverInstances2ErrorBody]] = _DiscoverInstances2Error()
