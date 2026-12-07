from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.provider_service_type import ProviderServiceTypeOrStr
from .provider_component_schema import ProviderComponentSchema, ProviderComponentSchemaDict
from .provider_endpoint_configuration import ProviderEndpointConfiguration, ProviderEndpointConfigurationDict
from .provider_id_name_space_configuration import ProviderIdNameSpaceConfiguration, ProviderIdNameSpaceConfigurationDict
from .provider_intermediate_data_access_configuration import (
    ProviderIntermediateDataAccessConfiguration,
    ProviderIntermediateDataAccessConfigurationDict,
)


class GetProviderServiceOutput(SdkBaseModel):
    provider_name: str = Field(alias="providerName")
    """The name of the provider. This name is typically the company name."""

    provider_service_name: str = Field(alias="providerServiceName")
    """The name of the product that the provider service provides."""

    provider_service_display_name: str = Field(alias="providerServiceDisplayName")
    """The display name of the provider service."""

    provider_service_type: ProviderServiceTypeOrStr = Field(alias="providerServiceType")
    """The type of provider service."""

    provider_service_arn: str = Field(alias="providerServiceArn")
    """The ARN (Amazon Resource Name) that Entity Resolution generated for the provider service."""

    provider_configuration_definition: Optional[dict[str, Any]] = Field(
        default=UNSET, alias="providerConfigurationDefinition"
    )
    """The definition of the provider configuration."""

    provider_id_name_space_configuration: Optional[ProviderIdNameSpaceConfiguration] = Field(
        default=UNSET, alias="providerIdNameSpaceConfiguration"
    )
    provider_job_configuration: Optional[dict[str, Any]] = Field(default=UNSET, alias="providerJobConfiguration")
    """Provider service job configurations."""

    provider_endpoint_configuration: ProviderEndpointConfiguration = Field(alias="providerEndpointConfiguration")
    """Exactly one member is set."""

    anonymized_output: bool = Field(alias="anonymizedOutput")
    """Specifies whether output data from the provider is anonymized. A value of TRUE means the output will be
    anonymized and you can't relate the data that comes back from the provider to the identifying input. A value of
    FALSE means the output won't be anonymized and you can relate the data that comes back from the provider to your
    source data."""

    provider_entity_output_definition: dict[str, Any] = Field(alias="providerEntityOutputDefinition")
    """The definition of the provider entity output."""

    provider_intermediate_data_access_configuration: Optional[ProviderIntermediateDataAccessConfiguration] = Field(
        default=UNSET, alias="providerIntermediateDataAccessConfiguration"
    )
    provider_component_schema: Optional[ProviderComponentSchema] = Field(default=UNSET, alias="providerComponentSchema")


class GetProviderServiceOutputDict(TypedDict):
    provider_name: str
    provider_service_name: str
    provider_service_display_name: str
    provider_service_type: ProviderServiceTypeOrStr
    provider_service_arn: str
    provider_configuration_definition: NotRequired[dict[str, Any]]
    provider_id_name_space_configuration: NotRequired[ProviderIdNameSpaceConfigurationDict]
    provider_job_configuration: NotRequired[dict[str, Any]]
    provider_endpoint_configuration: ProviderEndpointConfigurationDict
    anonymized_output: bool
    provider_entity_output_definition: dict[str, Any]
    provider_intermediate_data_access_configuration: NotRequired[ProviderIntermediateDataAccessConfigurationDict]
    provider_component_schema: NotRequired[ProviderComponentSchemaDict]
