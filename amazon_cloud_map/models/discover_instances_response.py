from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .http_instance_summary import HttpInstanceSummary, HttpInstanceSummaryDict


class DiscoverInstancesResponse(SdkBaseModel):
    instances: Optional[list[HttpInstanceSummary]] = Field(default=UNSET, alias="Instances")
    """A complex type that contains one HttpInstanceSummary for each registered instance."""

    instances_revision: Optional[int] = Field(default=UNSET, alias="InstancesRevision")
    """The increasing revision associated to the response Instances list. If a new instance is registered or
    deregistered, the InstancesRevision updates. The health status updates don't update InstancesRevision."""


class DiscoverInstancesResponseDict(TypedDict):
    instances: NotRequired[list[HttpInstanceSummaryDict]]
    instances_revision: NotRequired[int]
