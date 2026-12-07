from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.resolution_type import ResolutionTypeOrStr
from .provider_properties import ProviderProperties, ProviderPropertiesDict
from .rule_based_properties import RuleBasedProperties, RuleBasedPropertiesDict
from .rule_condition_properties import RuleConditionProperties, RuleConditionPropertiesDict


class ResolutionTechniques(SdkBaseModel):
    resolution_type: ResolutionTypeOrStr = Field(alias="resolutionType")
    """The type of matching workflow to create. Specify one of the following types: RULE_MATCHING: Match records using
    configurable rule-based criteria ML_MATCHING: Match records using machine learning models PROVIDER: Match records
    using a third-party matching provider"""

    rule_based_properties: Optional[RuleBasedProperties] = Field(default=UNSET, alias="ruleBasedProperties")
    rule_condition_properties: Optional[RuleConditionProperties] = Field(default=UNSET, alias="ruleConditionProperties")
    enable_real_time_matching: Optional[bool] = Field(default=UNSET, alias="enableRealTimeMatching")
    """Specifies whether real-time matching is enabled for the rule-based matching workflow. When you enable real-time
    matching, you can use the GenerateMatchId operation with the workflow."""

    provider_properties: Optional[ProviderProperties] = Field(default=UNSET, alias="providerProperties")


class ResolutionTechniquesDict(TypedDict):
    resolution_type: ResolutionTypeOrStr
    rule_based_properties: NotRequired[RuleBasedPropertiesDict]
    rule_condition_properties: NotRequired[RuleConditionPropertiesDict]
    enable_real_time_matching: NotRequired[bool]
    provider_properties: NotRequired[ProviderPropertiesDict]
