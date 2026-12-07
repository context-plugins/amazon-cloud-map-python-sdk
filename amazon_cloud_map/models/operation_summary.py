from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_operation_summary import StatusOperationSummaryOrStr


class OperationSummary(SdkBaseModel):
    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The ID for an operation."""

    status: Optional[StatusOperationSummaryOrStr] = Field(default=UNSET, alias="Status")
    """The status of the operation. Values include the following: SUBMITTED: This is the initial state immediately after
    you submit a request. PENDING: Cloud Map is performing the operation. SUCCESS: The operation succeeded. FAIL: The
    operation failed. For the failure reason, see ErrorMessage."""


class OperationSummaryDict(TypedDict):
    id: NotRequired[str]
    status: NotRequired[StatusOperationSummaryOrStr]
