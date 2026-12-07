from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class IdMappingJobMetrics(SdkBaseModel):
    input_records: Optional[int] = Field(default=UNSET, alias="inputRecords")
    """The total number of records that were input for processing."""

    total_records_processed: Optional[int] = Field(default=UNSET, alias="totalRecordsProcessed")
    """The total number of records that were processed."""

    records_not_processed: Optional[int] = Field(default=UNSET, alias="recordsNotProcessed")
    """The total number of records that did not get processed."""

    delete_records_processed: Optional[int] = Field(default=UNSET, alias="deleteRecordsProcessed")
    """The number of records processed that were marked for deletion in the input file using the DELETE schema mapping
    field. These are the records to be removed from the ID mapping table."""

    total_mapped_records: Optional[int] = Field(default=UNSET, alias="totalMappedRecords")
    """The total number of records that were mapped."""

    total_mapped_source_records: Optional[int] = Field(default=UNSET, alias="totalMappedSourceRecords")
    """The total number of mapped source records."""

    total_mapped_target_records: Optional[int] = Field(default=UNSET, alias="totalMappedTargetRecords")
    """The total number of distinct mapped target records."""

    unique_records_loaded: Optional[int] = Field(default=UNSET, alias="uniqueRecordsLoaded")
    """The number of de-duplicated processed records across all runs, excluding deletion-related records. Duplicates are
    determined by the field marked as UNIQUE_ID in your schema mapping. Records sharing the same value in this field are
    considered duplicates. For example, if you specified "customer_id" as a UNIQUE_ID field and had three records with
    the same customer_id value, they would count as one unique record in this metric."""

    new_mapped_records: Optional[int] = Field(default=UNSET, alias="newMappedRecords")
    """The number of new mapped records."""

    new_mapped_source_records: Optional[int] = Field(default=UNSET, alias="newMappedSourceRecords")
    """The number of new source records mapped."""

    new_mapped_target_records: Optional[int] = Field(default=UNSET, alias="newMappedTargetRecords")
    """The number of new mapped target records."""

    new_unique_records_loaded: Optional[int] = Field(default=UNSET, alias="newUniqueRecordsLoaded")
    """The number of new unique records processed in the current job run, after removing duplicates. This metric
    excludes deletion-related records. Duplicates are determined by the field marked as UNIQUE_ID in your schema
    mapping. Records sharing the same value in this field are considered duplicates. For example, if your current run
    processes five new records with the same UNIQUE_ID value, they would count as one new unique record in this
    metric."""

    mapped_records_removed: Optional[int] = Field(default=UNSET, alias="mappedRecordsRemoved")
    """The number of mapped records removed."""

    mapped_source_records_removed: Optional[int] = Field(default=UNSET, alias="mappedSourceRecordsRemoved")
    """The number of source records removed due to ID mapping."""

    mapped_target_records_removed: Optional[int] = Field(default=UNSET, alias="mappedTargetRecordsRemoved")
    """The number of mapped target records removed."""


class IdMappingJobMetricsDict(TypedDict):
    input_records: NotRequired[int]
    total_records_processed: NotRequired[int]
    records_not_processed: NotRequired[int]
    delete_records_processed: NotRequired[int]
    total_mapped_records: NotRequired[int]
    total_mapped_source_records: NotRequired[int]
    total_mapped_target_records: NotRequired[int]
    unique_records_loaded: NotRequired[int]
    new_mapped_records: NotRequired[int]
    new_mapped_source_records: NotRequired[int]
    new_mapped_target_records: NotRequired[int]
    new_unique_records_loaded: NotRequired[int]
    mapped_records_removed: NotRequired[int]
    mapped_source_records_removed: NotRequired[int]
    mapped_target_records_removed: NotRequired[int]
