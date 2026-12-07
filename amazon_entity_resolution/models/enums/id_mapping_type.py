from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IdMappingType(str, Enum):
    """The type of ID mapping."""

    PROVIDER = "PROVIDER"
    RULE_BASED = "RULE_BASED"

    __str__ = str.__str__


IdMappingTypeOrStr: TypeAlias = Annotated[IdMappingType | str, open_enum_validator(IdMappingType)]
