from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .job_summary import JobSummary, JobSummaryDict


class ListIdMappingJobsOutput(SdkBaseModel):
    jobs: Optional[list[JobSummary]] = UNSET
    """A list of JobSummary objects."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The pagination token from the previous API call."""


class ListIdMappingJobsOutputDict(TypedDict):
    jobs: NotRequired[list[JobSummaryDict]]
    next_token: NotRequired[str]
