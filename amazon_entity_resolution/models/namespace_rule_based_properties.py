from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.attribute_matching_model_aws_entity_resolution_idnamespaces_api import (
    AttributeMatchingModelAwsEntityResolutionIdnamespacesApiOrStr,
)
from .enums.record_matching_model_aws_entity_resolution_idnamespaces_api import (
    RecordMatchingModelAwsEntityResolutionIdnamespacesApiOrStr,
)
from .enums.rule_definition_type_aws_entity_resolution_idnamespaces_api import (
    RuleDefinitionTypeAwsEntityResolutionIdnamespacesApiOrStr,
)
from .rule import Rule, RuleDict


class NamespaceRuleBasedProperties(SdkBaseModel):
    rules: Optional[list[Rule]] = UNSET
    """The rules for the ID namespace."""

    rule_definition_types: Optional[list[RuleDefinitionTypeAwsEntityResolutionIdnamespacesApiOrStr]] = Field(
        default=UNSET, alias="ruleDefinitionTypes"
    )
    """The sets of rules you can use in an ID mapping workflow. The limitations specified for the source and target must
    be compatible."""

    attribute_matching_model: Optional[AttributeMatchingModelAwsEntityResolutionIdnamespacesApiOrStr] = Field(
        default=UNSET, alias="attributeMatchingModel"
    )
    """The comparison type. You can either choose ONE_TO_ONE or MANY_TO_MANY as the attributeMatchingModel. If you
    choose ONE_TO_ONE, the system can only match attributes if the sub-types are an exact match. For example, for the
    Email attribute type, the system will only consider it a match if the value of the Email field of Profile A matches
    the value of the Email field of Profile B. If you choose MANY_TO_MANY, the system can match attributes across the
    sub-types of an attribute type. For example, if the value of the Email field of Profile A matches the value of
    BusinessEmail field of Profile B, the"""

    record_matching_models: Optional[list[RecordMatchingModelAwsEntityResolutionIdnamespacesApiOrStr]] = Field(
        default=UNSET, alias="recordMatchingModels"
    )
    """The type of matching record that is allowed to be used in an ID mapping workflow. If the value is set to
    ONE_SOURCE_TO_ONE_TARGET, only one record in the source is matched to one record in the target. If the value is set
    to MANY_SOURCE_TO_ONE_TARGET, all matching records in the source are matched to one record in the target."""


class NamespaceRuleBasedPropertiesDict(TypedDict):
    rules: NotRequired[list[RuleDict]]
    rule_definition_types: NotRequired[list[RuleDefinitionTypeAwsEntityResolutionIdnamespacesApiOrStr]]
    attribute_matching_model: NotRequired[AttributeMatchingModelAwsEntityResolutionIdnamespacesApiOrStr]
    record_matching_models: NotRequired[list[RecordMatchingModelAwsEntityResolutionIdnamespacesApiOrStr]]
