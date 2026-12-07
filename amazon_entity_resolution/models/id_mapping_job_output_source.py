from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class IdMappingJobOutputSource(SdkBaseModel):
    role_arn: str = Field(alias="roleArn")
    """The Amazon Resource Name (ARN) of the IAM role. Entity Resolution assumes this role to access Amazon Web Services
    resources on your behalf as part of workflow execution."""

    output_s3_path: str = Field(alias="outputS3Path")
    """The S3 path to which Entity Resolution will write the output table."""

    kms_arn: Optional[str] = Field(default=UNSET, alias="KMSArn")
    """Customer KMS ARN for encryption at rest. If not provided, system will use an Entity Resolution managed KMS
    key."""


class IdMappingJobOutputSourceDict(TypedDict):
    role_arn: str
    output_s3_path: str
    kms_arn: NotRequired[str]
