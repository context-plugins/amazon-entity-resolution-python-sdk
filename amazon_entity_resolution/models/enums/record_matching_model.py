from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RecordMatchingModel(str, Enum):
    """The type of matching record that is allowed to be used in an ID mapping workflow. If the value is set to
    ONE_SOURCE_TO_ONE_TARGET, only one record in the source can be matched to the same record in the target. If the
    value is set to MANY_SOURCE_TO_ONE_TARGET, multiple records in the source can be matched to one record in the
    target."""

    ONE_SOURCE_TO_ONE_TARGET = "ONE_SOURCE_TO_ONE_TARGET"
    MANY_SOURCE_TO_ONE_TARGET = "MANY_SOURCE_TO_ONE_TARGET"

    __str__ = str.__str__


RecordMatchingModelOrStr: TypeAlias = Annotated[RecordMatchingModel | str, open_enum_validator(RecordMatchingModel)]
