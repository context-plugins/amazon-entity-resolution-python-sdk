from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class IdMappingWorkflowOutputSource(SdkBaseModel):
    kms_arn: Optional[str] = Field(default=UNSET, alias="KMSArn")
    """Customer KMS ARN for encryption at rest. If not provided, system will use an Entity Resolution managed KMS
    key."""

    output_s3_path: str = Field(alias="outputS3Path")
    """The S3 path to which Entity Resolution will write the output table."""


class IdMappingWorkflowOutputSourceDict(TypedDict):
    kms_arn: NotRequired[str]
    output_s3_path: str
