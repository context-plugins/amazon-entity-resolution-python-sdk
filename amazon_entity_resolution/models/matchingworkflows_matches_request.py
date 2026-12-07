from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class MatchingworkflowsMatchesRequest(SdkBaseModel):
    record: dict[str, str]
    """The record to fetch the Match ID for."""

    apply_normalization: Optional[bool] = Field(default=UNSET, alias="applyNormalization")
    """Normalizes the attributes defined in the schema in the input data. For example, if an attribute has an
    AttributeType of PHONE_NUMBER, and the data in the input table is in a format of 1234567890, Entity Resolution will
    normalize this field in the output to (123)-456-7890."""


class MatchingworkflowsMatchesRequestDict(TypedDict):
    record: dict[str, str]
    apply_normalization: NotRequired[bool]
