from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetInstanceRequest(SdkBaseModel):
    service_id: str = Field(alias="ServiceId")
    """The ID or Amazon Resource Name (ARN) of the service that the instance is associated with. For services created in
    a shared namespace, specify the service ARN. For more information about shared namespaces, see Cross-account Cloud
    Map namespace sharing in the Cloud Map Developer Guide."""

    instance_id: str = Field(alias="InstanceId")
    """The ID of the instance that you want to get information about."""


class GetInstanceRequestDict(TypedDict):
    service_id: str
    instance_id: str
