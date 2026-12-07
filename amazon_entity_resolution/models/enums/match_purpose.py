from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MatchPurpose(str, Enum):
    """An indicator of whether to generate IDs and index the data or not. If you choose IDENTIFIER_GENERATION, the
    process generates IDs and indexes the data. If you choose INDEXING, the process indexes the data without generating
    IDs."""

    IDENTIFIER_GENERATION = "IDENTIFIER_GENERATION"
    INDEXING = "INDEXING"

    __str__ = str.__str__


MatchPurposeOrStr: TypeAlias = Annotated[MatchPurpose | str, open_enum_validator(MatchPurpose)]
