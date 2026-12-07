from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ResolutionTypeMatchingWorkflowSummary(str, Enum):
    """The method that has been specified for data matching, either using matching provided by Entity Resolution or
    through a provider service."""

    RULE_MATCHING = "RULE_MATCHING"
    ML_MATCHING = "ML_MATCHING"
    PROVIDER = "PROVIDER"

    __str__ = str.__str__


ResolutionTypeMatchingWorkflowSummaryOrStr: TypeAlias = Annotated[
    ResolutionTypeMatchingWorkflowSummary | str, open_enum_validator(ResolutionTypeMatchingWorkflowSummary)
]
