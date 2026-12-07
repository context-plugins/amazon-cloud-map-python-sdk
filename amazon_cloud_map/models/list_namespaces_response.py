from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .namespace_summary import NamespaceSummary, NamespaceSummaryDict


class ListNamespacesResponse(SdkBaseModel):
    namespaces: Optional[list[NamespaceSummary]] = Field(default=UNSET, alias="Namespaces")
    """An array that contains one NamespaceSummary object for each namespace that matches the specified filter
    criteria."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If the response contains NextToken, submit another ListNamespaces request to get the next group of results.
    Specify the value of NextToken from the previous response in the next request. Cloud Map gets MaxResults namespaces
    and then filters them based on the specified criteria. It's possible that no namespaces in the first MaxResults
    namespaces matched the specified criteria but that subsequent groups of MaxResults namespaces do contain namespaces
    that match the criteria."""


class ListNamespacesResponseDict(TypedDict):
    namespaces: NotRequired[list[NamespaceSummaryDict]]
    next_token: NotRequired[str]
