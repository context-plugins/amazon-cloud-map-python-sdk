from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeregisterInstanceRequest(SdkBaseModel):
    service_id: str = Field(alias="ServiceId")
    """The ID or Amazon Resource Name (ARN) of the service that the instance is associated with. If the namespace
    associated with the service is shared with your account, specify the service ARN. For more information about shared
    namespaces, see Cross-account Cloud Map namespace sharing in the Cloud Map Developer Guide."""

    instance_id: str = Field(alias="InstanceId")
    """The value that you specified for Id in the RegisterInstance request."""


class DeregisterInstanceRequestDict(TypedDict):
    service_id: str
    instance_id: str
