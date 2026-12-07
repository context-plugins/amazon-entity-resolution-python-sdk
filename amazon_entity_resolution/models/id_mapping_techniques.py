from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.id_mapping_type import IdMappingTypeOrStr
from .id_mapping_rule_based_properties import IdMappingRuleBasedProperties, IdMappingRuleBasedPropertiesDict
from .provider_properties import ProviderProperties, ProviderPropertiesDict


class IdMappingTechniques(SdkBaseModel):
    id_mapping_type: IdMappingTypeOrStr = Field(alias="idMappingType")
    """The type of ID mapping."""

    rule_based_properties: Optional[IdMappingRuleBasedProperties] = Field(default=UNSET, alias="ruleBasedProperties")
    provider_properties: Optional[ProviderProperties] = Field(default=UNSET, alias="providerProperties")


class IdMappingTechniquesDict(TypedDict):
    id_mapping_type: IdMappingTypeOrStr
    rule_based_properties: NotRequired[IdMappingRuleBasedPropertiesDict]
    provider_properties: NotRequired[ProviderPropertiesDict]
