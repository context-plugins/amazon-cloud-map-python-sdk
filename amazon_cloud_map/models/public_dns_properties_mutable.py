from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .soa import Soa, SoaDict


class PublicDnsPropertiesMutable(SdkBaseModel):
    soa: Soa = Field(alias="SOA")


class PublicDnsPropertiesMutableDict(TypedDict):
    soa: SoaDict
