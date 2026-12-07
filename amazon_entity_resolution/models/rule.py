from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class Rule(SdkBaseModel):
    rule_name: str = Field(alias="ruleName")
    """A name for the matching rule."""

    matching_keys: list[str] = Field(alias="matchingKeys")
    """A list of MatchingKeys. The MatchingKeys must have been defined in the SchemaMapping. Two records are considered
    to match according to this rule if all of the MatchingKeys match."""


class RuleDict(TypedDict):
    rule_name: str
    matching_keys: list[str]
