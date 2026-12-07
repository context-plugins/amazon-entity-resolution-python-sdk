from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.provider_service_type import ProviderServiceTypeOrStr


class ProviderServiceSummary(SdkBaseModel):
    provider_service_arn: str = Field(alias="providerServiceArn")
    """The ARN (Amazon Resource Name) that Entity Resolution generated for the providerService."""

    provider_name: str = Field(alias="providerName")
    """The name of the provider. This name is typically the company name."""

    provider_service_display_name: str = Field(alias="providerServiceDisplayName")
    """The display name of the provider service."""

    provider_service_name: str = Field(alias="providerServiceName")
    """The name of the product that the provider service provides."""

    provider_service_type: ProviderServiceTypeOrStr = Field(alias="providerServiceType")
    """The type of provider service."""


class ProviderServiceSummaryDict(TypedDict):
    provider_service_arn: str
    provider_name: str
    provider_service_display_name: str
    provider_service_name: str
    provider_service_type: ProviderServiceTypeOrStr
