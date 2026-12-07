from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .service import Service, ServiceDict


class GetServiceResponse(SdkBaseModel):
    service: Optional[Service] = Field(default=UNSET, alias="Service")


class GetServiceResponseDict(TypedDict):
    service: NotRequired[ServiceDict]
