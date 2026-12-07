from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.attribute_matching_model import AttributeMatchingModelOrStr
from .enums.record_matching_model import RecordMatchingModelOrStr
from .enums.rule_definition_type import RuleDefinitionTypeOrStr
from .rule import Rule, RuleDict


class IdMappingRuleBasedProperties(SdkBaseModel):
    rules: Optional[list[Rule]] = UNSET
    """The rules that can be used for ID mapping."""

    rule_definition_type: RuleDefinitionTypeOrStr = Field(alias="ruleDefinitionType")
    """The set of rules you can use in an ID mapping workflow. The limitations specified for the source or target to
    define the match rules must be compatible."""

    attribute_matching_model: AttributeMatchingModelOrStr = Field(alias="attributeMatchingModel")
    """The comparison type. You can either choose ONE_TO_ONE or MANY_TO_MANY as the attributeMatchingModel. If you
    choose ONE_TO_ONE, the system can only match attributes if the sub-types are an exact match. For example, for the
    Email attribute type, the system will only consider it a match if the value of the Email field of Profile A matches
    the value of the Email field of Profile B. If you choose MANY_TO_MANY, the system can match attributes across the
    sub-types of an attribute type. For example, if the value of the Email field of Profile A matches the value of the
    BusinessEmail field of Profile B,"""

    record_matching_model: RecordMatchingModelOrStr = Field(alias="recordMatchingModel")
    """The type of matching record that is allowed to be used in an ID mapping workflow. If the value is set to
    ONE_SOURCE_TO_ONE_TARGET, only one record in the source can be matched to the same record in the target. If the
    value is set to MANY_SOURCE_TO_ONE_TARGET, multiple records in the source can be matched to one record in the
    target."""


class IdMappingRuleBasedPropertiesDict(TypedDict):
    rules: NotRequired[list[RuleDict]]
    rule_definition_type: RuleDefinitionTypeOrStr
    attribute_matching_model: AttributeMatchingModelOrStr
    record_matching_model: RecordMatchingModelOrStr
