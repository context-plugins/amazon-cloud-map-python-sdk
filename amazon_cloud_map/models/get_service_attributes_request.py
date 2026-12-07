from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetServiceAttributesRequest(SdkBaseModel):
    service_id: str = Field(alias="ServiceId")
    """The ID or Amazon Resource Name (ARN) of the service that you want to get attributes for. For services created in
    a namespace shared with your Amazon Web Services account, specify the service ARN. For more information about shared
    namespaces, see Cross-account Cloud Map namespace sharing in the Cloud Map Developer Guide."""


class GetServiceAttributesRequestDict(TypedDict):
    service_id: str
