from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .intermediate_source_configuration import IntermediateSourceConfiguration, IntermediateSourceConfigurationDict


class ProviderProperties(SdkBaseModel):
    provider_service_arn: str = Field(alias="providerServiceArn")
    """The ARN of the provider service."""

    provider_configuration: Optional[dict[str, Any]] = Field(default=UNSET, alias="providerConfiguration")
    """The required configuration fields to use with the provider service."""

    intermediate_source_configuration: Optional[IntermediateSourceConfiguration] = Field(
        default=UNSET, alias="intermediateSourceConfiguration"
    )


class ProviderPropertiesDict(TypedDict):
    provider_service_arn: str
    provider_configuration: NotRequired[dict[str, Any]]
    intermediate_source_configuration: NotRequired[IntermediateSourceConfigurationDict]
