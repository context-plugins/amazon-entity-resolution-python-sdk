from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class SchemaMappingSummary(SdkBaseModel):
    schema_name: str = Field(alias="schemaName")
    """The name of the schema."""

    schema_arn: str = Field(alias="schemaArn")
    """The ARN (Amazon Resource Name) that Entity Resolution generated for the SchemaMapping."""

    created_at: str = Field(alias="createdAt")
    """The timestamp of when the SchemaMapping was created."""

    updated_at: str = Field(alias="updatedAt")
    """The timestamp of when the SchemaMapping was last updated."""

    has_workflows: bool = Field(alias="hasWorkflows")
    """Specifies whether the schema mapping has been applied to a workflow."""


class SchemaMappingSummaryDict(TypedDict):
    schema_name: str
    schema_arn: str
    created_at: str
    updated_at: str
    has_workflows: bool
