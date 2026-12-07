from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AttributeMatchingModelAwsEntityResolutionMatchingworkflowsApi(str, Enum):
    """The comparison type. You can choose ONE_TO_ONE or MANY_TO_MANY as the attributeMatchingModel. If you choose
    ONE_TO_ONE, the system can only match attributes if the sub-types are an exact match. For example, for the Email
    attribute type, the system will only consider it a match if the value of the Email field of Profile A matches the
    value of the Email field of Profile B. If you choose MANY_TO_MANY, the system can match attributes across the
    sub-types of an attribute type. For example, if the value of the Email field of Profile A and the value of
    BusinessEmail field of Profile B matches, the tw"""

    ONE_TO_ONE = "ONE_TO_ONE"
    MANY_TO_MANY = "MANY_TO_MANY"

    __str__ = str.__str__


AttributeMatchingModelAwsEntityResolutionMatchingworkflowsApiOrStr: TypeAlias = Annotated[
    AttributeMatchingModelAwsEntityResolutionMatchingworkflowsApi | str,
    open_enum_validator(AttributeMatchingModelAwsEntityResolutionMatchingworkflowsApi),
]
