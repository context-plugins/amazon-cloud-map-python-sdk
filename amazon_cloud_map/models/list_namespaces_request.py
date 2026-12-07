from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .namespace_filter import NamespaceFilter, NamespaceFilterDict


class ListNamespacesRequest(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """For the first ListNamespaces request, omit this value. If the response contains NextToken, submit another
    ListNamespaces request to get the next group of results. Specify the value of NextToken from the previous response
    in the next request. Cloud Map gets MaxResults namespaces and then filters them based on the specified criteria.
    It's possible that no namespaces in the first MaxResults namespaces matched the specified criteria but that
    subsequent groups of MaxResults namespaces do contain namespaces that match the criteria."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of namespaces that you want Cloud Map to return in the response to a ListNamespaces request.
    If you don't specify a value for MaxResults, Cloud Map returns up to 100 namespaces."""

    filters: Optional[list[NamespaceFilter]] = Field(default=UNSET, alias="Filters")
    """A complex type that contains specifications for the namespaces that you want to list. If you specify more than
    one filter, a namespace must match all filters to be returned by ListNamespaces."""


class ListNamespacesRequestDict(TypedDict):
    next_token: NotRequired[str]
    max_results: NotRequired[int]
    filters: NotRequired[list[NamespaceFilterDict]]
