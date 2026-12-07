from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ProviderIdNameSpaceConfiguration(SdkBaseModel):
    description: Optional[str] = UNSET
    """The description of the ID namespace."""

    provider_target_configuration_definition: Optional[dict[str, Any]] = Field(
        default=UNSET, alias="providerTargetConfigurationDefinition"
    )
    """Configurations required for the target ID namespace."""

    provider_source_configuration_definition: Optional[dict[str, Any]] = Field(
        default=UNSET, alias="providerSourceConfigurationDefinition"
    )
    """Configurations required for the source ID namespace."""


class ProviderIdNameSpaceConfigurationDict(TypedDict):
    description: NotRequired[str]
    provider_target_configuration_definition: NotRequired[dict[str, Any]]
    provider_source_configuration_definition: NotRequired[dict[str, Any]]
