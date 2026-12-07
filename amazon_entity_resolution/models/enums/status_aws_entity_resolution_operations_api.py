from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAwsEntityResolutionOperationsApi(str, Enum):
    """The status of the batch delete unique ID operation."""

    COMPLETED = "COMPLETED"
    ACCEPTED = "ACCEPTED"

    __str__ = str.__str__


StatusAwsEntityResolutionOperationsApiOrStr: TypeAlias = Annotated[
    StatusAwsEntityResolutionOperationsApi | str, open_enum_validator(StatusAwsEntityResolutionOperationsApi)
]
