from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .provider_schema_attribute import ProviderSchemaAttribute, ProviderSchemaAttributeDict


class ProviderComponentSchema(SdkBaseModel):
    schemas: Optional[list[list[str]]] = UNSET
    """Input schema for the provider service."""

    provider_schema_attributes: Optional[list[ProviderSchemaAttribute]] = Field(
        default=UNSET, alias="providerSchemaAttributes"
    )
    """The provider schema attributes."""


class ProviderComponentSchemaDict(TypedDict):
    schemas: NotRequired[list[list[str]]]
    provider_schema_attributes: NotRequired[list[ProviderSchemaAttributeDict]]
