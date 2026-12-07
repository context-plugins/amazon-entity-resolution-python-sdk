from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.id_mapping_type import IdMappingTypeOrStr
from .namespace_provider_properties import NamespaceProviderProperties, NamespaceProviderPropertiesDict
from .namespace_rule_based_properties import NamespaceRuleBasedProperties, NamespaceRuleBasedPropertiesDict


class IdNamespaceIdMappingWorkflowProperties(SdkBaseModel):
    id_mapping_type: IdMappingTypeOrStr = Field(alias="idMappingType")
    """The type of ID mapping."""

    rule_based_properties: Optional[NamespaceRuleBasedProperties] = Field(default=UNSET, alias="ruleBasedProperties")
    provider_properties: Optional[NamespaceProviderProperties] = Field(default=UNSET, alias="providerProperties")


class IdNamespaceIdMappingWorkflowPropertiesDict(TypedDict):
    id_mapping_type: IdMappingTypeOrStr
    rule_based_properties: NotRequired[NamespaceRuleBasedPropertiesDict]
    provider_properties: NotRequired[NamespaceProviderPropertiesDict]
