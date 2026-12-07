from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NameAwsCloudMapServicesApi(str, Enum):
    """Specify the services that you want to get using one of the following. NAMESPACE_ID: Gets the services associated
    with the specified namespace. RESOURCE_OWNER: Gets the services associated with the namespaces created by your
    Amazon Web Services account or by other accounts. This can be used to filter for services created in a shared
    namespace. For more information about shared namespaces, see Cross-account Cloud Map namespace sharing in the Cloud
    Map Developer Guide."""

    NAMESPACE_ID = "NAMESPACE_ID"
    RESOURCE_OWNER = "RESOURCE_OWNER"

    __str__ = str.__str__


NameAwsCloudMapServicesApiOrStr: TypeAlias = Annotated[
    NameAwsCloudMapServicesApi | str, open_enum_validator(NameAwsCloudMapServicesApi)
]
