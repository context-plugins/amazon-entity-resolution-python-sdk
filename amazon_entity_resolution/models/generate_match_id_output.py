from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .failed_record import FailedRecord, FailedRecordDict
from .match_group import MatchGroup, MatchGroupDict


class GenerateMatchIdOutput(SdkBaseModel):
    match_groups: list[MatchGroup] = Field(alias="matchGroups")
    """The match groups from the generated match ID."""

    failed_records: list[FailedRecord] = Field(alias="failedRecords")
    """The records that didn't receive a generated Match ID."""


class GenerateMatchIdOutputDict(TypedDict):
    match_groups: list[MatchGroupDict]
    failed_records: list[FailedRecordDict]
