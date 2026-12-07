from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetServiceRequest(SdkBaseModel):
    id: str = Field(alias="Id")
    """The ID or Amazon Resource Name (ARN) of the service that you want to get settings for. For services created by
    consumers in a shared namespace, specify the service ARN. For more information about shared namespaces, see
    Cross-account Cloud Map namespace sharing in the Cloud Map Developer Guide."""


class GetServiceRequestDict(TypedDict):
    id: str
