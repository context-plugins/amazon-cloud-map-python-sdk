from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class SoaChange(SdkBaseModel):
    ttl: int = Field(alias="TTL")
    """The updated time to live (TTL) for purposes of negative caching."""


class SoaChangeDict(TypedDict):
    ttl: int
