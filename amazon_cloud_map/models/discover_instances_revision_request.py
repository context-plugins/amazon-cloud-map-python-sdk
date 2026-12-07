from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DiscoverInstancesRevisionRequest(SdkBaseModel):
    namespace_name: str = Field(alias="NamespaceName")
    """The HttpName name of the namespace. The HttpName is found in the HttpProperties member of the Properties member
    of the namespace."""

    service_name: str = Field(alias="ServiceName")
    """The name of the service that you specified when you registered the instance."""

    owner_account: Optional[str] = Field(default=UNSET, alias="OwnerAccount")
    """The ID of the Amazon Web Services account that owns the namespace associated with the instance, as specified in
    the namespace ResourceOwner field. For instances associated with namespaces that are shared with your account, you
    must specify an OwnerAccount. For more information about shared namespaces, see Cross-account Cloud Map namespace
    sharing in the Cloud Map Developer Guide."""


class DiscoverInstancesRevisionRequestDict(TypedDict):
    namespace_name: str
    service_name: str
    owner_account: NotRequired[str]
