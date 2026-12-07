from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteServiceRequest(SdkBaseModel):
    id: str = Field(alias="Id")
    """The ID or Amazon Resource Name (ARN) of the service that you want to delete. If the namespace associated with the
    service is shared with your Amazon Web Services account, specify the service ARN. For more information about shared
    namespaces, see Cross-account Cloud Map namespace sharing."""


class DeleteServiceRequestDict(TypedDict):
    id: str
