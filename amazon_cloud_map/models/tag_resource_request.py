from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .tag_model import TagModel, TagModelDict


class TagResourceRequest(SdkBaseModel):
    resource_arn: str = Field(alias="ResourceARN")
    """The Amazon Resource Name (ARN) of the resource that you want to retrieve tags for."""

    tags: list[TagModel] = Field(alias="Tags")
    """The tags to add to the specified resource. Specifying the tag key is required. You can set the value of a tag to
    an empty string, but you can't set the value of a tag to null."""


class TagResourceRequestDict(TypedDict):
    resource_arn: str
    tags: list[TagModelDict]
