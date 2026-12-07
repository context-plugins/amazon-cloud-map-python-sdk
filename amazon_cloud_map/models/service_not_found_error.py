from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ServiceNotFoundError(SdkBaseModel):
    message: Optional[str] = Field(default=UNSET, alias="Message")


class ServiceNotFoundErrorDict(TypedDict):
    message: NotRequired[str]
