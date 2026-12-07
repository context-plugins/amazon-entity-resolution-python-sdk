from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class JobMetrics(SdkBaseModel):
    input_records: Optional[int] = Field(default=UNSET, alias="inputRecords")
    """The total number of input records."""

    total_records_processed: Optional[int] = Field(default=UNSET, alias="totalRecordsProcessed")
    """The total number of records processed."""

    records_not_processed: Optional[int] = Field(default=UNSET, alias="recordsNotProcessed")
    """The total number of records that did not get processed."""

    delete_records_processed: Optional[int] = Field(default=UNSET, alias="deleteRecordsProcessed")
    """The number of records processed that were marked for deletion (DELETE = True) in the input file. This metric
    tracks records flagged for removal during the job execution."""

    match_ids: Optional[int] = Field(default=UNSET, alias="matchIDs")
    """The total number of matchIDs generated."""


class JobMetricsDict(TypedDict):
    input_records: NotRequired[int]
    total_records_processed: NotRequired[int]
    records_not_processed: NotRequired[int]
    delete_records_processed: NotRequired[int]
    match_ids: NotRequired[int]
