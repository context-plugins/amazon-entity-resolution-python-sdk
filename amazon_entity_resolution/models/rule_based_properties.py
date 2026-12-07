from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.attribute_matching_model_aws_entity_resolution_matchingworkflows_api import (
    AttributeMatchingModelAwsEntityResolutionMatchingworkflowsApiOrStr,
)
from .enums.match_purpose import MatchPurposeOrStr
from .rule import Rule, RuleDict


class RuleBasedProperties(SdkBaseModel):
    rules: list[Rule]
    """A list of Rule objects, each of which have fields RuleName and MatchingKeys."""

    attribute_matching_model: AttributeMatchingModelAwsEntityResolutionMatchingworkflowsApiOrStr = Field(
        alias="attributeMatchingModel"
    )
    """The comparison type. You can choose ONE_TO_ONE or MANY_TO_MANY as the attributeMatchingModel. If you choose
    ONE_TO_ONE, the system can only match attributes if the sub-types are an exact match. For example, for the Email
    attribute type, the system will only consider it a match if the value of the Email field of Profile A matches the
    value of the Email field of Profile B. If you choose MANY_TO_MANY, the system can match attributes across the
    sub-types of an attribute type. For example, if the value of the Email field of Profile A and the value of
    BusinessEmail field of Profile B matches, the tw"""

    match_purpose: Optional[MatchPurposeOrStr] = Field(default=UNSET, alias="matchPurpose")
    """An indicator of whether to generate IDs and index the data or not. If you choose IDENTIFIER_GENERATION, the
    process generates IDs and indexes the data. If you choose INDEXING, the process indexes the data without generating
    IDs."""


class RuleBasedPropertiesDict(TypedDict):
    rules: list[RuleDict]
    attribute_matching_model: AttributeMatchingModelAwsEntityResolutionMatchingworkflowsApiOrStr
    match_purpose: NotRequired[MatchPurposeOrStr]
