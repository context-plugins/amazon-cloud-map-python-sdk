from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DiscoverInstancesRevisionResponse(SdkBaseModel):
    instances_revision: Optional[int] = Field(default=UNSET, alias="InstancesRevision")
    """The increasing revision associated to the response Instances list. If a new instance is registered or
    deregistered, the InstancesRevision updates. The health status updates don't update InstancesRevision."""


class DiscoverInstancesRevisionResponseDict(TypedDict):
    instances_revision: NotRequired[int]
