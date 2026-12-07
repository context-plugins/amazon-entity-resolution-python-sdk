from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IncrementalRunTypeAwsEntityResolutionMatchingworkflowsApi(str, Enum):
    """The type of incremental run. The only valid value is IMMEDIATE. This appears as "Automatic" in the console. For
    workflows where resolutionType is PROVIDER, incremental processing is not supported."""

    IMMEDIATE = "IMMEDIATE"

    __str__ = str.__str__


IncrementalRunTypeAwsEntityResolutionMatchingworkflowsApiOrStr: TypeAlias = Annotated[
    IncrementalRunTypeAwsEntityResolutionMatchingworkflowsApi | str,
    open_enum_validator(IncrementalRunTypeAwsEntityResolutionMatchingworkflowsApi),
]
