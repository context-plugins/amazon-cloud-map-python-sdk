from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteNamespaceRequest(SdkBaseModel):
    id: str = Field(alias="Id")
    """The ID or Amazon Resource Name (ARN) of the namespace that you want to delete."""


class DeleteNamespaceRequestDict(TypedDict):
    id: str
