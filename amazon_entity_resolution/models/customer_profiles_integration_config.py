from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CustomerProfilesIntegrationConfig(SdkBaseModel):
    domain_arn: str = Field(alias="domainArn")
    """The Amazon Resource Name (ARN) of the Customer Profiles domain where the matched output will be sent."""

    object_type_arn: str = Field(alias="objectTypeArn")
    """The Amazon Resource Name (ARN) of the Customer Profiles object type that defines the structure for the matched
    customer data."""


class CustomerProfilesIntegrationConfigDict(TypedDict):
    domain_arn: str
    object_type_arn: str
