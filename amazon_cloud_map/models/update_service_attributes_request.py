from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UpdateServiceAttributesRequest(SdkBaseModel):
    service_id: str = Field(alias="ServiceId")
    """The ID or Amazon Resource Name (ARN) of the service that you want to update. For services created in a namespace
    shared with your Amazon Web Services account, specify the service ARN."""

    attributes: dict[str, str] = Field(alias="Attributes")
    """A string map that contains attribute key-value pairs."""


class UpdateServiceAttributesRequestDict(TypedDict):
    service_id: str
    attributes: dict[str, str]
