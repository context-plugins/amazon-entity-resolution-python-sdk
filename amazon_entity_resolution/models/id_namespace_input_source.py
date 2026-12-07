from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class IdNamespaceInputSource(SdkBaseModel):
    input_source_arn: str = Field(alias="inputSourceARN")
    """An Glue table Amazon Resource Name (ARN) or a matching workflow ARN for the input source table."""

    schema_name: Optional[str] = Field(default=UNSET, alias="schemaName")
    """The name of the schema."""


class IdNamespaceInputSourceDict(TypedDict):
    input_source_arn: str
    schema_name: NotRequired[str]
