from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_aws_entity_resolution_operations_api import TypeAwsEntityResolutionOperationsApiOrStr


class ProviderSchemaAttribute(SdkBaseModel):
    field_name: str = Field(alias="fieldName")
    """The field name."""

    type_: TypeAwsEntityResolutionOperationsApiOrStr = Field(alias="type")
    """The type of the provider schema attribute. LiveRamp supports: NAME | NAME_FIRST | NAME_MIDDLE | NAME_LAST |
    ADDRESS | ADDRESS_STREET1 | ADDRESS_STREET2 | ADDRESS_STREET3 | ADDRESS_CITY | ADDRESS_STATE | ADDRESS_COUNTRY |
    ADDRESS_POSTALCODE | PHONE | PHONE_NUMBER | EMAIL_ADDRESS | UNIQUE_ID | PROVIDER_ID TransUnion supports: NAME |
    NAME_FIRST | NAME_LAST | ADDRESS | ADDRESS_CITY | ADDRESS_STATE | ADDRESS_COUNTRY | ADDRESS_POSTALCODE |
    PHONE_NUMBER | EMAIL_ADDRESS | UNIQUE_ID | DATE | IPV4 | IPV6 | MAID Unified ID 2.0 supports: PHONE_NUMBER |
    EMAIL_ADDRESS | UNIQUE_ID"""

    sub_type: Optional[str] = Field(default=UNSET, alias="subType")
    """The sub type of the provider schema attribute."""

    hashing: Optional[bool] = UNSET
    """The hashing attribute of the provider schema."""


class ProviderSchemaAttributeDict(TypedDict):
    field_name: str
    type_: TypeAwsEntityResolutionOperationsApiOrStr
    sub_type: NotRequired[str]
    hashing: NotRequired[bool]
