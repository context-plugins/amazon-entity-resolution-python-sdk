from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ResolutionType(str, Enum):
    """The type of matching workflow to create. Specify one of the following types: RULE_MATCHING: Match records using
    configurable rule-based criteria ML_MATCHING: Match records using machine learning models PROVIDER: Match records
    using a third-party matching provider"""

    RULE_MATCHING = "RULE_MATCHING"
    ML_MATCHING = "ML_MATCHING"
    PROVIDER = "PROVIDER"

    __str__ = str.__str__


ResolutionTypeOrStr: TypeAlias = Annotated[ResolutionType | str, open_enum_validator(ResolutionType)]
