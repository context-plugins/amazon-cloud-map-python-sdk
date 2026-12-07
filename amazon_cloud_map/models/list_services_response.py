from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .service_summary import ServiceSummary, ServiceSummaryDict


class ListServicesResponse(SdkBaseModel):
    services: Optional[list[ServiceSummary]] = Field(default=UNSET, alias="Services")
    """An array that contains one ServiceSummary object for each service that matches the specified filter criteria."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If the response contains NextToken, submit another ListServices request to get the next group of results. Specify
    the value of NextToken from the previous response in the next request. Cloud Map gets MaxResults services and then
    filters them based on the specified criteria. It's possible that no services in the first MaxResults services
    matched the specified criteria but that subsequent groups of MaxResults services do contain services that match the
    criteria."""


class ListServicesResponseDict(TypedDict):
    services: NotRequired[list[ServiceSummaryDict]]
    next_token: NotRequired[str]
