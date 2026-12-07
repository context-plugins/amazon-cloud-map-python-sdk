from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.health_status import HealthStatusOrStr


class DiscoverInstancesRequest(SdkBaseModel):
    namespace_name: str = Field(alias="NamespaceName")
    """The HttpName name of the namespace. The HttpName is found in the HttpProperties member of the Properties member
    of the namespace. In most cases, Name and HttpName match. However, if you reuse Name for namespace creation, a
    generated hash is added to HttpName to distinguish the two."""

    service_name: str = Field(alias="ServiceName")
    """The name of the service that you specified when you registered the instance."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of instances that you want Cloud Map to return in the response to a DiscoverInstances request.
    If you don't specify a value for MaxResults, Cloud Map returns up to 100 instances."""

    query_parameters: Optional[dict[str, str]] = Field(default=UNSET, alias="QueryParameters")
    """Filters to scope the results based on custom attributes for the instance (for example, {version=v1, az=1a}). Only
    instances that match all the specified key-value pairs are returned."""

    optional_parameters: Optional[dict[str, str]] = Field(default=UNSET, alias="OptionalParameters")
    """Opportunistic filters to scope the results based on custom attributes. If there are instances that match both the
    filters specified in both the QueryParameters parameter and this parameter, all of these instances are returned.
    Otherwise, the filters are ignored, and only instances that match the filters that are specified in the
    QueryParameters parameter are returned."""

    health_status: Optional[HealthStatusOrStr] = Field(default=UNSET, alias="HealthStatus")
    """The health status of the instances that you want to discover. This parameter is ignored for services that don't
    have a health check configured, and all instances are returned. HEALTHY Returns healthy instances. UNHEALTHY Returns
    unhealthy instances. ALL Returns all instances. HEALTHY_OR_ELSE_ALL Returns healthy instances, unless none are
    reporting a healthy state. In that case, return all instances. This is also called failing open."""

    owner_account: Optional[str] = Field(default=UNSET, alias="OwnerAccount")
    """The ID of the Amazon Web Services account that owns the namespace associated with the instance, as specified in
    the namespace ResourceOwner field. For instances associated with namespaces that are shared with your account, you
    must specify an OwnerAccount."""


class DiscoverInstancesRequestDict(TypedDict):
    namespace_name: str
    service_name: str
    max_results: NotRequired[int]
    query_parameters: NotRequired[dict[str, str]]
    optional_parameters: NotRequired[dict[str, str]]
    health_status: NotRequired[HealthStatusOrStr]
    owner_account: NotRequired[str]
