from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .soa import Soa, SoaDict


class PrivateDnsPropertiesMutable(SdkBaseModel):
    soa: Soa = Field(alias="SOA")


class PrivateDnsPropertiesMutableDict(TypedDict):
    soa: SoaDict
