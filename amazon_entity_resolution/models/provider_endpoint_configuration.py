from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .provider_marketplace_configuration import ProviderMarketplaceConfiguration, ProviderMarketplaceConfigurationDict


class ProviderEndpointConfiguration(SdkBaseModel):
    """Exactly one member is set."""

    marketplace_configuration: Optional[ProviderMarketplaceConfiguration] = Field(
        default=UNSET, alias="marketplaceConfiguration"
    )


class ProviderEndpointConfigurationDict(TypedDict):
    marketplace_configuration: NotRequired[ProviderMarketplaceConfigurationDict]
