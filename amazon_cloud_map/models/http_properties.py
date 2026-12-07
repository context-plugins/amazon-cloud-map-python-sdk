from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class HttpProperties(SdkBaseModel):
    http_name: Optional[str] = Field(default=UNSET, alias="HttpName")
    """The name of an HTTP namespace."""


class HttpPropertiesDict(TypedDict):
    http_name: NotRequired[str]
