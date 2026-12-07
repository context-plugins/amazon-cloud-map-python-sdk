from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DuplicateRequestError(SdkBaseModel):
    message: Optional[str] = Field(default=UNSET, alias="Message")
    duplicate_operation_id: Optional[str] = Field(default=UNSET, alias="DuplicateOperationId")
    """The ID of the operation that's already in progress."""


class DuplicateRequestErrorDict(TypedDict):
    message: NotRequired[str]
    duplicate_operation_id: NotRequired[str]
