from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetInstancesHealthStatusRequest(SdkBaseModel):
    service_id: str = Field(alias="ServiceId")
    """The ID or Amazon Resource Name (ARN) of the service that the instance is associated with. For services created in
    a shared namespace, specify the service ARN. For more information about shared namespaces, see Cross-account Cloud
    Map namespace sharing in the Cloud Map Developer Guide."""

    instances: Optional[list[str]] = Field(default=UNSET, alias="Instances")
    """An array that contains the IDs of all the instances that you want to get the health status for. If you omit
    Instances, Cloud Map returns the health status for all the instances that are associated with the specified service.
    To get the IDs for the instances that you've registered by using a specified service, submit a ListInstances
    request."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of instances that you want Cloud Map to return in the response to a GetInstancesHealthStatus
    request. If you don't specify a value for MaxResults, Cloud Map returns up to 100 instances."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """For the first GetInstancesHealthStatus request, omit this value. If more than MaxResults instances match the
    specified criteria, you can submit another GetInstancesHealthStatus request to get the next group of results.
    Specify the value of NextToken from the previous response in the next request."""


class GetInstancesHealthStatusRequestDict(TypedDict):
    service_id: str
    instances: NotRequired[list[str]]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
