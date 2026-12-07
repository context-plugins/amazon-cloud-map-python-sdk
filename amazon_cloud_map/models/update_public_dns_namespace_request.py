from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .public_dns_namespace_change import PublicDnsNamespaceChange, PublicDnsNamespaceChangeDict


class UpdatePublicDnsNamespaceRequest(SdkBaseModel):
    id: str = Field(alias="Id")
    """The ID or Amazon Resource Name (ARN) of the namespace being updated."""

    updater_request_id: Optional[str] = Field(default=UNSET, alias="UpdaterRequestId")
    """A unique string that identifies the request and that allows failed UpdatePublicDnsNamespace requests to be
    retried without the risk of running the operation twice. UpdaterRequestId can be any unique string (for example, a
    date/timestamp)."""

    namespace: PublicDnsNamespaceChange = Field(alias="Namespace")


class UpdatePublicDnsNamespaceRequestDict(TypedDict):
    id: str
    updater_request_id: NotRequired[str]
    namespace: PublicDnsNamespaceChangeDict
