from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class Soa(SdkBaseModel):
    ttl: int = Field(alias="TTL")
    """The time to live (TTL) for purposes of negative caching."""


class SoaDict(TypedDict):
    ttl: int
