from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .schema_input_attribute import SchemaInputAttribute, SchemaInputAttributeDict


class SchemasRequestUpdateSchemaMapping(SdkBaseModel):
    description: Optional[str] = UNSET
    """A description of the schema."""

    mapped_input_fields: list[SchemaInputAttribute] = Field(alias="mappedInputFields")
    """A list of MappedInputFields. Each MappedInputField corresponds to a column the source data table, and contains
    column name plus additional information that Entity Resolution uses for matching."""


class SchemasRequestUpdateSchemaMappingDict(TypedDict):
    description: NotRequired[str]
    mapped_input_fields: list[SchemaInputAttributeDict]
