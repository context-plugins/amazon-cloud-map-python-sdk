from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetOperationRequest(SdkBaseModel):
    operation_id: str = Field(alias="OperationId")
    """The ID of the operation that you want to get more information about."""

    owner_account: Optional[str] = Field(default=UNSET, alias="OwnerAccount")
    """The ID of the Amazon Web Services account that owns the namespace associated with the operation, as specified in
    the namespace ResourceOwner field. For operations associated with namespaces that are shared with your account, you
    must specify an OwnerAccount."""


class GetOperationRequestDict(TypedDict):
    operation_id: str
    owner_account: NotRequired[str]
