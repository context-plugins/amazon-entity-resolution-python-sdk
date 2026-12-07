from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ProcessingType(str, Enum):
    """The processing mode that determines how Match IDs are generated and results are saved. Each mode provides
    different levels of accuracy, response time, and completeness of results. If not specified, defaults to CONSISTENT.
    CONSISTENT: Performs immediate lookup and matching against all existing records, with results saved synchronously.
    Provides highest accuracy but slower response time. EVENTUAL (shown as Background in the console): Performs initial
    match ID lookup or generation immediately, with record updates processed asynchronously in the background. Offers
    faster initial response time, wit"""

    CONSISTENT = "CONSISTENT"
    EVENTUAL = "EVENTUAL"
    EVENTUAL_NO_LOOKUP = "EVENTUAL_NO_LOOKUP"

    __str__ = str.__str__


ProcessingTypeOrStr: TypeAlias = Annotated[ProcessingType | str, open_enum_validator(ProcessingType)]
