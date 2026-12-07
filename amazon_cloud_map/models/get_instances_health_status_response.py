from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status import StatusOrStr


class GetInstancesHealthStatusResponse(SdkBaseModel):
    status: Optional[dict[str, StatusOrStr]] = Field(default=UNSET, alias="Status")
    """A complex type that contains the IDs and the health status of the instances that you specified in the
    GetInstancesHealthStatus request."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If more than MaxResults instances match the specified criteria, you can submit another GetInstancesHealthStatus
    request to get the next group of results. Specify the value of NextToken from the previous response in the next
    request."""


class GetInstancesHealthStatusResponseDict(TypedDict):
    status: NotRequired[dict[str, StatusOrStr]]
    next_token: NotRequired[str]
