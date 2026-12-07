from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_aws_entity_resolution_schemas_api import TypeAwsEntityResolutionSchemasApiOrStr


class SchemaInputAttribute(SdkBaseModel):
    field_name: str = Field(alias="fieldName")
    """A string containing the field name."""

    type_: TypeAwsEntityResolutionSchemasApiOrStr = Field(alias="type")
    """The type of the attribute, selected from a list of values. LiveRamp supports: NAME | NAME_FIRST | NAME_MIDDLE |
    NAME_LAST | ADDRESS | ADDRESS_STREET1 | ADDRESS_STREET2 | ADDRESS_STREET3 | ADDRESS_CITY | ADDRESS_STATE |
    ADDRESS_COUNTRY | ADDRESS_POSTALCODE | PHONE | PHONE_NUMBER | EMAIL_ADDRESS | UNIQUE_ID | PROVIDER_ID TransUnion
    supports: NAME | NAME_FIRST | NAME_LAST | ADDRESS | ADDRESS_CITY | ADDRESS_STATE | ADDRESS_COUNTRY |
    ADDRESS_POSTALCODE | PHONE_NUMBER | EMAIL_ADDRESS | UNIQUE_ID | IPV4 | IPV6 | MAID Unified ID 2.0 supports:
    PHONE_NUMBER | EMAIL_ADDRESS | UNIQUE_ID Normalization is o"""

    group_name: Optional[str] = Field(default=UNSET, alias="groupName")
    """A string that instructs Entity Resolution to combine several columns into a unified column with the identical
    attribute type. For example, when working with columns such as NAME_FIRST, NAME_MIDDLE, and NAME_LAST, assigning
    them a common groupName will prompt Entity Resolution to concatenate them into a single value."""

    match_key: Optional[str] = Field(default=UNSET, alias="matchKey")
    """A key that allows grouping of multiple input attributes into a unified matching group. For example, consider a
    scenario where the source table contains various addresses, such as business_address and shipping_address. By
    assigning a matchKey called address to both attributes, Entity Resolution will match records across these fields to
    create a consolidated matching group. If no matchKey is specified for a column, it won't be utilized for matching
    purposes but will still be included in the output table."""

    sub_type: Optional[str] = Field(default=UNSET, alias="subType")
    """The subtype of the attribute, selected from a list of values."""

    hashed: Optional[bool] = UNSET
    """Indicates if the column values are hashed in the schema input. If the value is set to TRUE, the column values are
    hashed. If the value is set to FALSE, the column values are cleartext."""


class SchemaInputAttributeDict(TypedDict):
    field_name: str
    type_: TypeAwsEntityResolutionSchemasApiOrStr
    group_name: NotRequired[str]
    match_key: NotRequired[str]
    sub_type: NotRequired[str]
    hashed: NotRequired[bool]
