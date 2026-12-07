from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class IntermediateSourceConfiguration(SdkBaseModel):
    intermediate_s3_path: str = Field(alias="intermediateS3Path")
    """The Amazon S3 location (bucket and prefix). For example: s3://provider_bucket/DOC-EXAMPLE-BUCKET"""


class IntermediateSourceConfigurationDict(TypedDict):
    intermediate_s3_path: str
