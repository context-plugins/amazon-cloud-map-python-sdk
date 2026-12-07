from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .operation import Operation, OperationDict


class GetOperationResponse(SdkBaseModel):
    operation: Optional[Operation] = Field(default=UNSET, alias="Operation")


class GetOperationResponseDict(TypedDict):
    operation: NotRequired[OperationDict]
