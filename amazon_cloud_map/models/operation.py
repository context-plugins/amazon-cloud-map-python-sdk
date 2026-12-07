from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_operation import StatusOperationOrStr
from .enums.type_aws_cloud_map_operations_api import TypeAwsCloudMapOperationsApiOrStr


class Operation(SdkBaseModel):
    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The ID of the operation that you want to get information about."""

    owner_account: Optional[str] = Field(default=UNSET, alias="OwnerAccount")
    """The ID of the Amazon Web Services account that owns the namespace associated with the operation."""

    type_: Optional[TypeAwsCloudMapOperationsApiOrStr] = Field(default=UNSET, alias="Type")
    """The name of the operation that's associated with the specified ID."""

    status: Optional[StatusOperationOrStr] = Field(default=UNSET, alias="Status")
    """The status of the operation. Values include the following: SUBMITTED This is the initial state that occurs
    immediately after you submit a request. PENDING Cloud Map is performing the operation. SUCCESS The operation
    succeeded. FAIL The operation failed. For the failure reason, see ErrorMessage."""

    error_message: Optional[str] = Field(default=UNSET, alias="ErrorMessage")
    """If the value of Status is FAIL, the reason that the operation failed."""

    error_code: Optional[str] = Field(default=UNSET, alias="ErrorCode")
    """The code associated with ErrorMessage. Values for ErrorCode include the following: ACCESS_DENIED
    CANNOT_CREATE_HOSTED_ZONE EXPIRED_TOKEN HOSTED_ZONE_NOT_FOUND INTERNAL_FAILURE INVALID_CHANGE_BATCH
    THROTTLED_REQUEST"""

    create_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreateDate")
    """The date and time that the request was submitted, in Unix date/time format and Coordinated Universal Time (UTC).
    The value of CreateDate is accurate to milliseconds. For example, the value 1516925490.087 represents Friday,
    January 26, 2018 12:11:30.087 AM."""

    update_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="UpdateDate")
    """The date and time that the value of Status changed to the current value, in Unix date/time format and Coordinated
    Universal Time (UTC). The value of UpdateDate is accurate to milliseconds. For example, the value 1516925490.087
    represents Friday, January 26, 2018 12:11:30.087 AM."""

    targets: Optional[dict[str, str]] = Field(default=UNSET, alias="Targets")
    """The name of the target entity that's associated with the operation: NAMESPACE The namespace ID is returned in the
    ResourceId property. SERVICE The service ID is returned in the ResourceId property. INSTANCE The instance ID is
    returned in the ResourceId property."""


class OperationDict(TypedDict):
    id: NotRequired[str]
    owner_account: NotRequired[str]
    type_: NotRequired[TypeAwsCloudMapOperationsApiOrStr]
    status: NotRequired[StatusOperationOrStr]
    error_message: NotRequired[str]
    error_code: NotRequired[str]
    create_date: NotRequired[RFC3339DateTime]
    update_date: NotRequired[RFC3339DateTime]
    targets: NotRequired[dict[str, str]]
