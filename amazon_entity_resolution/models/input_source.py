from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InputSource(SdkBaseModel):
    input_source_arn: str = Field(alias="inputSourceARN")
    """An Glue table Amazon Resource Name (ARN) for the input source table."""

    schema_name: str = Field(alias="schemaName")
    """The name of the schema to be retrieved."""

    apply_normalization: Optional[bool] = Field(default=UNSET, alias="applyNormalization")
    """Normalizes the attributes defined in the schema in the input data. For example, if an attribute has an
    AttributeType of PHONE_NUMBER, and the data in the input table is in a format of 1234567890, Entity Resolution will
    normalize this field in the output to (123)-456-7890."""


class InputSourceDict(TypedDict):
    input_source_arn: str
    schema_name: str
    apply_normalization: NotRequired[bool]
