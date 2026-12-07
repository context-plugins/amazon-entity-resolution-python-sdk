from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IncrementalRunType(str, Enum):
    """The incremental run type for an ID mapping workflow. It takes only one value: ON_DEMAND. This setting runs the ID
    mapping workflow when it's manually triggered through the StartIdMappingJob API."""

    ON_DEMAND = "ON_DEMAND"

    __str__ = str.__str__


IncrementalRunTypeOrStr: TypeAlias = Annotated[IncrementalRunType | str, open_enum_validator(IncrementalRunType)]
