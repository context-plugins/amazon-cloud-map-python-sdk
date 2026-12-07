from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.condition_aws_cloud_map_services_api import ConditionAwsCloudMapServicesApiOrStr
from .enums.name_aws_cloud_map_services_api import NameAwsCloudMapServicesApiOrStr


class ServiceFilter(SdkBaseModel):
    name: NameAwsCloudMapServicesApiOrStr = Field(alias="Name")
    """Specify the services that you want to get using one of the following. NAMESPACE_ID: Gets the services associated
    with the specified namespace. RESOURCE_OWNER: Gets the services associated with the namespaces created by your
    Amazon Web Services account or by other accounts. This can be used to filter for services created in a shared
    namespace. For more information about shared namespaces, see Cross-account Cloud Map namespace sharing in the Cloud
    Map Developer Guide."""

    values: list[str] = Field(alias="Values")
    """The values that are applicable to the value that you specify for Condition to filter the list of services.
    NAMESPACE_ID: Specify one namespace ID or ARN. Specify the namespace ARN for namespaces that are shared with your
    Amazon Web Services account. RESOURCE_OWNER: Specify one of SELF or OTHER_ACCOUNTS. SELF can be used to filter
    services associated with namespaces created by you and OTHER_ACCOUNTS can be used to filter services associated with
    namespaces that were shared with you."""

    condition: Optional[ConditionAwsCloudMapServicesApiOrStr] = Field(default=UNSET, alias="Condition")
    """The operator that you want to use to determine whether a service is returned by ListServices. Valid values for
    Condition include the following: EQ: When you specify EQ, specify one value. EQ is the default condition and can be
    omitted."""


class ServiceFilterDict(TypedDict):
    name: NameAwsCloudMapServicesApiOrStr
    values: list[str]
    condition: NotRequired[ConditionAwsCloudMapServicesApiOrStr]
