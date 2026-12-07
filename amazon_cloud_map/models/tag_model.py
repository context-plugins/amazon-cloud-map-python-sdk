from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TagModel(SdkBaseModel):
    key: str = Field(alias="Key")
    """The key identifier, or name, of the tag."""

    value: str = Field(alias="Value")
    """The string value that's associated with the key of the tag. You can set the value of a tag to an empty string,
    but you can't set the value of a tag to null."""


class TagModelDict(TypedDict):
    key: str
    value: str
