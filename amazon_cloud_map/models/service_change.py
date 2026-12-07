from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .dns_config_change import DnsConfigChange, DnsConfigChangeDict
from .health_check_config import HealthCheckConfig, HealthCheckConfigDict


class ServiceChange(SdkBaseModel):
    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description for the service."""

    dns_config: Optional[DnsConfigChange] = Field(default=UNSET, alias="DnsConfig")
    health_check_config: Optional[HealthCheckConfig] = Field(default=UNSET, alias="HealthCheckConfig")


class ServiceChangeDict(TypedDict):
    description: NotRequired[str]
    dns_config: NotRequired[DnsConfigChangeDict]
    health_check_config: NotRequired[HealthCheckConfigDict]
