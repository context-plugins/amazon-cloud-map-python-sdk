from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class HealthCheckCustomConfig(SdkBaseModel):
    failure_threshold: Optional[int] = Field(default=UNSET, alias="FailureThreshold")
    """This parameter is no longer supported and is always set to 1. Cloud Map waits for approximately 30 seconds after
    receiving an UpdateInstanceCustomHealthStatus request before changing the status of the service instance. The number
    of 30-second intervals that you want Cloud Map to wait after receiving an UpdateInstanceCustomHealthStatus request
    before it changes the health status of a service instance. Sending a second or subsequent
    UpdateInstanceCustomHealthStatus request with the same value before 30 seconds has passed doesn't accelerate the
    change. Cloud Map still waits 30 seconds after the f"""


class HealthCheckCustomConfigDict(TypedDict):
    failure_threshold: NotRequired[int]
