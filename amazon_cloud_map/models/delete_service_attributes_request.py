from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteServiceAttributesRequest(SdkBaseModel):
    service_id: str = Field(alias="ServiceId")
    """The ID or Amazon Resource Name (ARN) of the service from which the attributes will be deleted. For services
    created in a namespace shared with your Amazon Web Services account, specify the service ARN. For more information
    about shared namespaces, see Cross-account Cloud Map namespace sharing in the Cloud Map Developer Guide."""

    attributes: list[str] = Field(alias="Attributes")
    """A list of keys corresponding to each attribute that you want to delete."""


class DeleteServiceAttributesRequestDict(TypedDict):
    service_id: str
    attributes: list[str]
