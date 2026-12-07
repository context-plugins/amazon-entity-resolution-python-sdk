from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .customer_profiles_integration_config import (
    CustomerProfilesIntegrationConfig,
    CustomerProfilesIntegrationConfigDict,
)
from .output_attribute import OutputAttribute, OutputAttributeDict


class OutputSource(SdkBaseModel):
    kms_arn: Optional[str] = Field(default=UNSET, alias="KMSArn")
    """Customer KMS ARN for encryption at rest. If not provided, system will use an Entity Resolution managed KMS
    key."""

    output_s3_path: Optional[str] = Field(default=UNSET, alias="outputS3Path")
    """The S3 path to which Entity Resolution will write the output table."""

    output: list[OutputAttribute]
    """A list of OutputAttribute objects, each of which have the fields Name and Hashed. Each of these objects selects a
    column to be included in the output table, and whether the values of the column should be hashed."""

    apply_normalization: Optional[bool] = Field(default=UNSET, alias="applyNormalization")
    """Normalizes the attributes defined in the schema in the input data. For example, if an attribute has an
    AttributeType of PHONE_NUMBER, and the data in the input table is in a format of 1234567890, Entity Resolution will
    normalize this field in the output to (123)-456-7890."""

    customer_profiles_integration_config: Optional[CustomerProfilesIntegrationConfig] = Field(
        default=UNSET, alias="customerProfilesIntegrationConfig"
    )


class OutputSourceDict(TypedDict):
    kms_arn: NotRequired[str]
    output_s3_path: NotRequired[str]
    output: list[OutputAttributeDict]
    apply_normalization: NotRequired[bool]
    customer_profiles_integration_config: NotRequired[CustomerProfilesIntegrationConfigDict]
