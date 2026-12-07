from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class MatchedRecord(SdkBaseModel):
    input_source_arn: str = Field(alias="inputSourceARN")
    """The input source ARN of the matched record."""

    record_id: str = Field(alias="recordId")
    """The record ID of the matched record."""


class MatchedRecordDict(TypedDict):
    input_source_arn: str
    record_id: str
