from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .matching_config import MatchingConfig, MatchingConfigDict
from .rule_condition import RuleCondition, RuleConditionDict


class RuleConditionProperties(SdkBaseModel):
    rules: list[RuleCondition]
    """A list of rule objects, each of which have fields ruleName and condition."""

    matching_config: Optional[MatchingConfig] = Field(default=UNSET, alias="matchingConfig")


class RuleConditionPropertiesDict(TypedDict):
    rules: list[RuleConditionDict]
    matching_config: NotRequired[MatchingConfigDict]
