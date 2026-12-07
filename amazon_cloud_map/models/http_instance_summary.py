from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.health_status_http_instance_summary import HealthStatusHttpInstanceSummaryOrStr


class HttpInstanceSummary(SdkBaseModel):
    instance_id: Optional[str] = Field(default=UNSET, alias="InstanceId")
    """The ID of an instance that matches the values that you specified in the request."""

    namespace_name: Optional[str] = Field(default=UNSET, alias="NamespaceName")
    """The HttpName name of the namespace. It's found in the HttpProperties member of the Properties member of the
    namespace."""

    service_name: Optional[str] = Field(default=UNSET, alias="ServiceName")
    """The name of the service that you specified when you registered the instance."""

    health_status: Optional[HealthStatusHttpInstanceSummaryOrStr] = Field(default=UNSET, alias="HealthStatus")
    """If you configured health checking in the service, the current health status of the service instance."""

    attributes: Optional[dict[str, str]] = Field(default=UNSET, alias="Attributes")
    """If you included any attributes when you registered the instance, the values of those attributes."""


class HttpInstanceSummaryDict(TypedDict):
    instance_id: NotRequired[str]
    namespace_name: NotRequired[str]
    service_name: NotRequired[str]
    health_status: NotRequired[HealthStatusHttpInstanceSummaryOrStr]
    attributes: NotRequired[dict[str, str]]
