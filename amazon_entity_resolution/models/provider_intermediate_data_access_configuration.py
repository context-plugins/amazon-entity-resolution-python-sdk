from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ProviderIntermediateDataAccessConfiguration(SdkBaseModel):
    aws_account_ids: Optional[list[str]] = Field(default=UNSET, alias="awsAccountIds")
    """The Amazon Web Services account that provider can use to read or write data into the customer's intermediate S3
    bucket."""

    required_bucket_actions: Optional[list[str]] = Field(default=UNSET, alias="requiredBucketActions")
    """The S3 bucket actions that the provider requires permission for."""


class ProviderIntermediateDataAccessConfigurationDict(TypedDict):
    aws_account_ids: NotRequired[list[str]]
    required_bucket_actions: NotRequired[list[str]]
