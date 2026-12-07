from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UntagResourceRequest(SdkBaseModel):
    resource_arn: str = Field(alias="ResourceARN")
    """The Amazon Resource Name (ARN) of the resource that you want to retrieve tags for."""

    tag_keys: list[str] = Field(alias="TagKeys")
    """The tag keys to remove from the specified resource."""


class UntagResourceRequestDict(TypedDict):
    resource_arn: str
    tag_keys: list[str]
