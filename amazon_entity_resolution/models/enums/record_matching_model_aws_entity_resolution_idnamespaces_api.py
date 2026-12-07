from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RecordMatchingModelAwsEntityResolutionIdnamespacesApi(str, Enum):
    ONE_SOURCE_TO_ONE_TARGET = "ONE_SOURCE_TO_ONE_TARGET"
    MANY_SOURCE_TO_ONE_TARGET = "MANY_SOURCE_TO_ONE_TARGET"

    __str__ = str.__str__


RecordMatchingModelAwsEntityResolutionIdnamespacesApiOrStr: TypeAlias = Annotated[
    RecordMatchingModelAwsEntityResolutionIdnamespacesApi | str,
    open_enum_validator(RecordMatchingModelAwsEntityResolutionIdnamespacesApi),
]
