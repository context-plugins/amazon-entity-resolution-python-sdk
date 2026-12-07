from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class NamespaceProviderProperties(SdkBaseModel):
    provider_service_arn: str = Field(alias="providerServiceArn")
    """The Amazon Resource Name (ARN) of the provider service."""

    provider_configuration: Optional[dict[str, Any]] = Field(default=UNSET, alias="providerConfiguration")
    """An object which defines any additional configurations required by the provider service."""


class NamespaceProviderPropertiesDict(TypedDict):
    provider_service_arn: str
    provider_configuration: NotRequired[dict[str, Any]]
