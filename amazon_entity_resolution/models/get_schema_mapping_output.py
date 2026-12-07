from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .schema_input_attribute import SchemaInputAttribute, SchemaInputAttributeDict


class GetSchemaMappingOutput(SdkBaseModel):
    schema_name: str = Field(alias="schemaName")
    """The name of the schema."""

    schema_arn: str = Field(alias="schemaArn")
    """The ARN (Amazon Resource Name) that Entity Resolution generated for the SchemaMapping."""

    description: Optional[str] = UNSET
    """A description of the schema."""

    mapped_input_fields: list[SchemaInputAttribute] = Field(alias="mappedInputFields")
    """A list of MappedInputFields. Each MappedInputField corresponds to a column the source data table, and contains
    column name plus additional information Entity Resolution uses for matching."""

    created_at: str = Field(alias="createdAt")
    """The timestamp of when the SchemaMapping was created."""

    updated_at: str = Field(alias="updatedAt")
    """The timestamp of when the SchemaMapping was last updated."""

    tags: Optional[dict[str, str]] = UNSET
    """The tags used to organize, track, or control access for this resource."""

    has_workflows: bool = Field(alias="hasWorkflows")
    """Specifies whether the schema mapping has been applied to a workflow."""


class GetSchemaMappingOutputDict(TypedDict):
    schema_name: str
    schema_arn: str
    description: NotRequired[str]
    mapped_input_fields: list[SchemaInputAttributeDict]
    created_at: str
    updated_at: str
    tags: NotRequired[dict[str, str]]
    has_workflows: bool
