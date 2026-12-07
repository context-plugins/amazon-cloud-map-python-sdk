from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .dns_record import DnsRecord, DnsRecordDict


class DnsConfigChange(SdkBaseModel):
    dns_records: list[DnsRecord] = Field(alias="DnsRecords")
    """An array that contains one DnsRecord object for each Route 53 record that you want Cloud Map to create when you
    register an instance."""


class DnsConfigChangeDict(TypedDict):
    dns_records: list[DnsRecordDict]
