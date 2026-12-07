from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeAwsEntityResolutionIdnamespacesApi(str, Enum):
    """The type of ID namespace. There are two types: SOURCE and TARGET. The SOURCE contains configurations for sourceId
    data that will be processed in an ID mapping workflow. The TARGET contains a configuration of targetId to which all
    sourceIds will resolve to."""

    SOURCE = "SOURCE"
    TARGET = "TARGET"

    __str__ = str.__str__


TypeAwsEntityResolutionIdnamespacesApiOrStr: TypeAlias = Annotated[
    TypeAwsEntityResolutionIdnamespacesApi | str, open_enum_validator(TypeAwsEntityResolutionIdnamespacesApi)
]
