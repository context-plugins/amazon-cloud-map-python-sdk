from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetNamespaceRequest(SdkBaseModel):
    id: str = Field(alias="Id")
    """The ID or Amazon Resource Name (ARN) of the namespace that you want to get information about. For namespaces
    shared with your Amazon Web Services account, specify the namespace ARN. For more information about shared
    namespaces, see Cross-account Cloud Map namespace sharing in the Cloud Map Developer Guide"""


class GetNamespaceRequestDict(TypedDict):
    id: str
