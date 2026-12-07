from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .service_filter import ServiceFilter, ServiceFilterDict


class ListServicesRequest(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """For the first ListServices request, omit this value. If the response contains NextToken, submit another
    ListServices request to get the next group of results. Specify the value of NextToken from the previous response in
    the next request. Cloud Map gets MaxResults services and then filters them based on the specified criteria. It's
    possible that no services in the first MaxResults services matched the specified criteria but that subsequent groups
    of MaxResults services do contain services that match the criteria."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of services that you want Cloud Map to return in the response to a ListServices request. If
    you don't specify a value for MaxResults, Cloud Map returns up to 100 services."""

    filters: Optional[list[ServiceFilter]] = Field(default=UNSET, alias="Filters")
    """A complex type that contains specifications for the namespaces that you want to list services for. If you specify
    more than one filter, an operation must match all filters to be returned by ListServices."""


class ListServicesRequestDict(TypedDict):
    next_token: NotRequired[str]
    max_results: NotRequired[int]
    filters: NotRequired[list[ServiceFilterDict]]
