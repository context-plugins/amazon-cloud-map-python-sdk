from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateServiceAttributesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateServiceAttributesError:
    def map(self, status_code: int, content: bytes) -> UpdateServiceAttributesErrorBody:
        match status_code:
            case 400 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_service_attributes_error_mapper: Final[
    ErrorMapper[UpdateServiceAttributesErrorBody]
] = _UpdateServiceAttributesError()
