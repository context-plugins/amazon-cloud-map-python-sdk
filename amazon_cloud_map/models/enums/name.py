from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Name(str, Enum):
    """Specify the namespaces that you want to get using one of the following. TYPE: Gets the namespaces of the
    specified type. NAME: Gets the namespaces with the specified name. HTTP_NAME: Gets the namespaces with the specified
    HTTP name. RESOURCE_OWNER: Gets the namespaces created by your Amazon Web Services account or by other accounts.
    This can be used to filter for shared namespaces. For more information about shared namespaces, see Cross-account
    Cloud Map namespace sharing in the Cloud Map Developer Guide."""

    TYPE = "TYPE"
    NAME = "NAME"
    HTTP_NAME = "HTTP_NAME"
    RESOURCE_OWNER = "RESOURCE_OWNER"

    __str__ = str.__str__


NameOrStr: TypeAlias = Annotated[Name | str, open_enum_validator(Name)]
