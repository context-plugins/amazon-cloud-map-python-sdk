from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .soa_change import SoaChange, SoaChangeDict


class PrivateDnsPropertiesMutableChange(SdkBaseModel):
    soa: SoaChange = Field(alias="SOA")


class PrivateDnsPropertiesMutableChangeDict(TypedDict):
    soa: SoaChangeDict
