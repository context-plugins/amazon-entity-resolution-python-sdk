from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RuleDefinitionTypeAwsEntityResolutionIdnamespacesApi(str, Enum):
    SOURCE = "SOURCE"
    TARGET = "TARGET"

    __str__ = str.__str__


RuleDefinitionTypeAwsEntityResolutionIdnamespacesApiOrStr: TypeAlias = Annotated[
    RuleDefinitionTypeAwsEntityResolutionIdnamespacesApi | str,
    open_enum_validator(RuleDefinitionTypeAwsEntityResolutionIdnamespacesApi),
]
