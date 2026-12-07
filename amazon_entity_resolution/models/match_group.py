from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .matched_record import MatchedRecord, MatchedRecordDict


class MatchGroup(SdkBaseModel):
    records: list[MatchedRecord]
    """The matched records."""

    match_id: str = Field(alias="matchId")
    """The match ID."""

    match_rule: str = Field(alias="matchRule")
    """The match rule of the match group."""


class MatchGroupDict(TypedDict):
    records: list[MatchedRecordDict]
    match_id: str
    match_rule: str
