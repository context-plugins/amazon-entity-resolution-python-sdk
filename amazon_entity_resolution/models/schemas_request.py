from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .schema_input_attribute import SchemaInputAttribute, SchemaInputAttributeDict


class SchemasRequest(SdkBaseModel):
    schema_name: str = Field(alias="schemaName")
    """The name of the schema. There can't be multiple SchemaMappings with the same name."""

    description: Optional[str] = UNSET
    """A description of the schema."""

    mapped_input_fields: list[SchemaInputAttribute] = Field(alias="mappedInputFields")
    """A list of MappedInputFields. Each MappedInputField corresponds to a column the source data table, and contains
    column name plus additional information that Entity Resolution uses for matching."""

    tags: Optional[dict[str, str]] = UNSET
    """The tags used to organize, track, or control access for this resource."""


class SchemasRequestDict(TypedDict):
    schema_name: str
    description: NotRequired[str]
    mapped_input_fields: list[SchemaInputAttributeDict]
    tags: NotRequired[dict[str, str]]
