from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type import TypeOrStr


class IdMappingWorkflowInputSource(SdkBaseModel):
    input_source_arn: str = Field(alias="inputSourceARN")
    """An Glue table Amazon Resource Name (ARN) or a matching workflow ARN for the input source table."""

    schema_name: Optional[str] = Field(default=UNSET, alias="schemaName")
    """The name of the schema to be retrieved."""

    type_: Optional[TypeOrStr] = Field(default=UNSET, alias="type")
    """The type of ID namespace. There are two types: SOURCE and TARGET. The SOURCE contains configurations for sourceId
    data that will be processed in an ID mapping workflow. The TARGET contains a configuration of targetId which all
    sourceIds will resolve to."""


class IdMappingWorkflowInputSourceDict(TypedDict):
    input_source_arn: str
    schema_name: NotRequired[str]
    type_: NotRequired[TypeOrStr]
