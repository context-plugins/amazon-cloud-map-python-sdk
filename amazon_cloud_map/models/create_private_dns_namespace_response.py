from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreatePrivateDnsNamespaceResponse(SdkBaseModel):
    operation_id: Optional[str] = Field(default=UNSET, alias="OperationId")
    """A value that you can use to determine whether the request completed successfully. To get the status of the
    operation, see GetOperation."""


class CreatePrivateDnsNamespaceResponseDict(TypedDict):
    operation_id: NotRequired[str]
