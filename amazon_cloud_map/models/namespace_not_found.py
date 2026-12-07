from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class NamespaceNotFound(SdkBaseModel):
    message: Optional[str] = Field(default=UNSET, alias="Message")


class NamespaceNotFoundDict(TypedDict):
    message: NotRequired[str]
