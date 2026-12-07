from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListInstancesRequest(SdkBaseModel):
    service_id: str = Field(alias="ServiceId")
    """The ID or Amazon Resource Name (ARN) of the service that you want to list instances for. For services created in
    a shared namespace, specify the service ARN. For more information about shared namespaces, see Cross-account Cloud
    Map namespace sharing in the Cloud Map Developer Guide."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """For the first ListInstances request, omit this value. If more than MaxResults instances match the specified
    criteria, you can submit another ListInstances request to get the next group of results. Specify the value of
    NextToken from the previous response in the next request."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of instances that you want Cloud Map to return in the response to a ListInstances request. If
    you don't specify a value for MaxResults, Cloud Map returns up to 100 instances."""


class ListInstancesRequestDict(TypedDict):
    service_id: str
    next_token: NotRequired[str]
    max_results: NotRequired[int]
