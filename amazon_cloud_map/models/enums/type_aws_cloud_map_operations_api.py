from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeAwsCloudMapOperationsApi(str, Enum):
    """The name of the operation that's associated with the specified ID."""

    CREATE_NAMESPACE = "CREATE_NAMESPACE"
    DELETE_NAMESPACE = "DELETE_NAMESPACE"
    UPDATE_NAMESPACE = "UPDATE_NAMESPACE"
    UPDATE_SERVICE = "UPDATE_SERVICE"
    REGISTER_INSTANCE = "REGISTER_INSTANCE"
    DEREGISTER_INSTANCE = "DEREGISTER_INSTANCE"

    __str__ = str.__str__


TypeAwsCloudMapOperationsApiOrStr: TypeAlias = Annotated[
    TypeAwsCloudMapOperationsApi | str, open_enum_validator(TypeAwsCloudMapOperationsApi)
]
