from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .http_namespace_change import HttpNamespaceChange, HttpNamespaceChangeDict


class UpdateHttpNamespaceRequest(SdkBaseModel):
    id: str = Field(alias="Id")
    """The ID or Amazon Resource Name (ARN) of the namespace that you want to update."""

    updater_request_id: Optional[str] = Field(default=UNSET, alias="UpdaterRequestId")
    """A unique string that identifies the request and that allows failed UpdateHttpNamespace requests to be retried
    without the risk of running the operation twice. UpdaterRequestId can be any unique string (for example, a
    date/timestamp)."""

    namespace: HttpNamespaceChange = Field(alias="Namespace")


class UpdateHttpNamespaceRequestDict(TypedDict):
    id: str
    updater_request_id: NotRequired[str]
    namespace: HttpNamespaceChangeDict
