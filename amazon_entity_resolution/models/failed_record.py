from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class FailedRecord(SdkBaseModel):
    input_source_arn: str = Field(alias="inputSourceARN")
    """The input source ARN of the record that didn't generate a Match ID."""

    unique_id: str = Field(alias="uniqueId")
    """The unique ID of the record that didn't generate a Match ID."""

    error_message: str = Field(alias="errorMessage")
    """The error message for the record that didn't generate a Match ID."""


class FailedRecordDict(TypedDict):
    input_source_arn: str
    unique_id: str
    error_message: str
