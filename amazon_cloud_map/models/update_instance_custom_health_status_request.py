from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.status_update_instance_custom_health_status_request import (
    StatusUpdateInstanceCustomHealthStatusRequestOrStr,
)


class UpdateInstanceCustomHealthStatusRequest(SdkBaseModel):
    service_id: str = Field(alias="ServiceId")
    """The ID or Amazon Resource Name (ARN) of the service that includes the configuration for the custom health check
    that you want to change the status for. For services created in a shared namespace, specify the service ARN. For
    more information about shared namespaces, see Cross-account Cloud Map namespace sharing in the Cloud Map Developer
    Guide."""

    instance_id: str = Field(alias="InstanceId")
    """The ID of the instance that you want to change the health status for."""

    status: StatusUpdateInstanceCustomHealthStatusRequestOrStr = Field(alias="Status")
    """The new status of the instance, HEALTHY or UNHEALTHY."""


class UpdateInstanceCustomHealthStatusRequestDict(TypedDict):
    service_id: str
    instance_id: str
    status: StatusUpdateInstanceCustomHealthStatusRequestOrStr
