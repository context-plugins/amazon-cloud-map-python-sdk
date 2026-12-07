from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .service_attributes import ServiceAttributes, ServiceAttributesDict


class GetServiceAttributesResponse(SdkBaseModel):
    service_attributes: Optional[ServiceAttributes] = Field(default=UNSET, alias="ServiceAttributes")


class GetServiceAttributesResponseDict(TypedDict):
    service_attributes: NotRequired[ServiceAttributesDict]
