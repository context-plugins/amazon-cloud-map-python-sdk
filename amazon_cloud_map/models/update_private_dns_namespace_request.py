from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .private_dns_namespace_change import PrivateDnsNamespaceChange, PrivateDnsNamespaceChangeDict


class UpdatePrivateDnsNamespaceRequest(SdkBaseModel):
    id: str = Field(alias="Id")
    """The ID or Amazon Resource Name (ARN) of the namespace that you want to update."""

    updater_request_id: Optional[str] = Field(default=UNSET, alias="UpdaterRequestId")
    """A unique string that identifies the request and that allows failed UpdatePrivateDnsNamespace requests to be
    retried without the risk of running the operation twice. UpdaterRequestId can be any unique string (for example, a
    date/timestamp)."""

    namespace: PrivateDnsNamespaceChange = Field(alias="Namespace")


class UpdatePrivateDnsNamespaceRequestDict(TypedDict):
    id: str
    updater_request_id: NotRequired[str]
    namespace: PrivateDnsNamespaceChangeDict
