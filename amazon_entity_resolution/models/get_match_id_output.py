from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetMatchIdOutput(SdkBaseModel):
    match_id: Optional[str] = Field(default=UNSET, alias="matchId")
    """The unique identifiers for this group of match records."""

    match_rule: Optional[str] = Field(default=UNSET, alias="matchRule")
    """The rule the record matched on."""


class GetMatchIdOutputDict(TypedDict):
    match_id: NotRequired[str]
    match_rule: NotRequired[str]
