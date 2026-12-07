from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DiscoverInstancesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DiscoverInstancesError:
    def map(self, status_code: int, content: bytes) -> DiscoverInstancesErrorBody:
        match status_code:
            case 400 | 404 | 429:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


discover_instances_error_mapper: Final[ErrorMapper[DiscoverInstancesErrorBody]] = _DiscoverInstancesError()
