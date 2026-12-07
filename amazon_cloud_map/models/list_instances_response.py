from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .instance_summary import InstanceSummary, InstanceSummaryDict


class ListInstancesResponse(SdkBaseModel):
    resource_owner: Optional[str] = Field(default=UNSET, alias="ResourceOwner")
    """The ID of the Amazon Web Services account that created the namespace that contains the specified service. If this
    isn't your account ID, it's the ID of the account that shared the namespace with your account."""

    instances: Optional[list[InstanceSummary]] = Field(default=UNSET, alias="Instances")
    """Summary information about the instances that are associated with the specified service."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If more than MaxResults instances match the specified criteria, you can submit another ListInstances request to
    get the next group of results. Specify the value of NextToken from the previous response in the next request."""


class ListInstancesResponseDict(TypedDict):
    resource_owner: NotRequired[str]
    instances: NotRequired[list[InstanceSummaryDict]]
    next_token: NotRequired[str]
