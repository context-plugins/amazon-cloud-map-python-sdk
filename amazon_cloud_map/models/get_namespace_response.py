from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .namespace import Namespace, NamespaceDict


class GetNamespaceResponse(SdkBaseModel):
    namespace: Optional[Namespace] = Field(default=UNSET, alias="Namespace")


class GetNamespaceResponseDict(TypedDict):
    namespace: NotRequired[NamespaceDict]
