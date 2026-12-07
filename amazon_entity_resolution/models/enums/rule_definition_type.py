from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RuleDefinitionType(str, Enum):
    """The set of rules you can use in an ID mapping workflow. The limitations specified for the source or target to
    define the match rules must be compatible."""

    SOURCE = "SOURCE"
    TARGET = "TARGET"

    __str__ = str.__str__


RuleDefinitionTypeOrStr: TypeAlias = Annotated[RuleDefinitionType | str, open_enum_validator(RuleDefinitionType)]
