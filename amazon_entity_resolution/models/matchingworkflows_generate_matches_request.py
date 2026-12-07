from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.processing_type import ProcessingTypeOrStr
from .record import Record, RecordDict


class MatchingworkflowsGenerateMatchesRequest(SdkBaseModel):
    records: list[Record]
    """The records to match."""

    processing_type: Optional[ProcessingTypeOrStr] = Field(default=UNSET, alias="processingType")
    """The processing mode that determines how Match IDs are generated and results are saved. Each mode provides
    different levels of accuracy, response time, and completeness of results. If not specified, defaults to CONSISTENT.
    CONSISTENT: Performs immediate lookup and matching against all existing records, with results saved synchronously.
    Provides highest accuracy but slower response time. EVENTUAL (shown as Background in the console): Performs initial
    match ID lookup or generation immediately, with record updates processed asynchronously in the background. Offers
    faster initial response time, wit"""


class MatchingworkflowsGenerateMatchesRequestDict(TypedDict):
    records: list[RecordDict]
    processing_type: NotRequired[ProcessingTypeOrStr]
