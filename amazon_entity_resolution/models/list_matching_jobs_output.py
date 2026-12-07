from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .job_summary import JobSummary, JobSummaryDict


class ListMatchingJobsOutput(SdkBaseModel):
    jobs: Optional[list[JobSummary]] = UNSET
    """A list of JobSummary objects, each of which contain the ID, status, start time, and end time of a job."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The pagination token from the previous API call."""


class ListMatchingJobsOutputDict(TypedDict):
    jobs: NotRequired[list[JobSummaryDict]]
    next_token: NotRequired[str]
