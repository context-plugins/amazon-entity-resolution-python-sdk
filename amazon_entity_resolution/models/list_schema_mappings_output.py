from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .schema_mapping_summary import SchemaMappingSummary, SchemaMappingSummaryDict


class ListSchemaMappingsOutput(SdkBaseModel):
    schema_list: Optional[list[SchemaMappingSummary]] = Field(default=UNSET, alias="schemaList")
    """A list of SchemaMappingSummary objects, each of which contain the fields SchemaName, SchemaArn, CreatedAt,
    UpdatedAt."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The pagination token from the previous API call."""


class ListSchemaMappingsOutputDict(TypedDict):
    schema_list: NotRequired[list[SchemaMappingSummaryDict]]
    next_token: NotRequired[str]
