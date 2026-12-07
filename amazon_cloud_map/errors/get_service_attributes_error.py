from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetServiceAttributesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetServiceAttributesError:
    def map(self, status_code: int, content: bytes) -> GetServiceAttributesErrorBody:
        match status_code:
            case 400 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_service_attributes_error_mapper: Final[ErrorMapper[GetServiceAttributesErrorBody]] = _GetServiceAttributesError()
