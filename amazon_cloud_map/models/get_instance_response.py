from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .instance import Instance, InstanceDict


class GetInstanceResponse(SdkBaseModel):
    resource_owner: Optional[str] = Field(default=UNSET, alias="ResourceOwner")
    """The ID of the Amazon Web Services account that created the namespace that contains the service that the instance
    is associated with. If this isn't your account ID, it's the ID of the account that shared the namespace with your
    account."""

    instance: Optional[Instance] = Field(default=UNSET, alias="Instance")


class GetInstanceResponseDict(TypedDict):
    resource_owner: NotRequired[str]
    instance: NotRequired[InstanceDict]
