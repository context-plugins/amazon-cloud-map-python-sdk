from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class HttpNamespaceChange(SdkBaseModel):
    description: str = Field(alias="Description")
    """An updated description for the HTTP namespace."""


class HttpNamespaceChangeDict(TypedDict):
    description: str
