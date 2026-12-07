from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class Record(SdkBaseModel):
    input_source_arn: str = Field(alias="inputSourceARN")
    """The input source ARN of the record."""

    unique_id: str = Field(alias="uniqueId")
    """The unique ID of the record."""

    record_attribute_map: dict[str, str] = Field(alias="recordAttributeMap")
    """The record's attribute map."""


class RecordDict(TypedDict):
    input_source_arn: str
    unique_id: str
    record_attribute_map: dict[str, str]
