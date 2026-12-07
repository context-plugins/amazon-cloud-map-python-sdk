from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .service import Service, ServiceDict


class CreateServiceResponse(SdkBaseModel):
    service: Optional[Service] = Field(default=UNSET, alias="Service")


class CreateServiceResponseDict(TypedDict):
    service: NotRequired[ServiceDict]
