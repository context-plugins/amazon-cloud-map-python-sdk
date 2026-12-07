from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .operation_summary import OperationSummary, OperationSummaryDict


class ListOperationsResponse(SdkBaseModel):
    operations: Optional[list[OperationSummary]] = Field(default=UNSET, alias="Operations")
    """Summary information about the operations that match the specified criteria."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If the response contains NextToken, submit another ListOperations request to get the next group of results.
    Specify the value of NextToken from the previous response in the next request. Cloud Map gets MaxResults operations
    and then filters them based on the specified criteria. It's possible that no operations in the first MaxResults
    operations matched the specified criteria but that subsequent groups of MaxResults operations do contain operations
    that match the criteria."""


class ListOperationsResponseDict(TypedDict):
    operations: NotRequired[list[OperationSummaryDict]]
    next_token: NotRequired[str]
