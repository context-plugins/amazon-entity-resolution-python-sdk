from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status import StatusOrStr
from .error_details import ErrorDetails, ErrorDetailsDict
from .job_metrics import JobMetrics, JobMetricsDict
from .job_output_source import JobOutputSource, JobOutputSourceDict


class GetMatchingJobOutput(SdkBaseModel):
    job_id: str = Field(alias="jobId")
    """The unique identifier of the matching job."""

    status: StatusOrStr
    """The current status of the job."""

    start_time: str = Field(alias="startTime")
    """The time at which the job was started."""

    end_time: Optional[str] = Field(default=UNSET, alias="endTime")
    """The time at which the job has finished."""

    metrics: Optional[JobMetrics] = UNSET
    error_details: Optional[ErrorDetails] = Field(default=UNSET, alias="errorDetails")
    output_source_config: Optional[list[JobOutputSource]] = Field(default=UNSET, alias="outputSourceConfig")
    """A list of OutputSource objects."""


class GetMatchingJobOutputDict(TypedDict):
    job_id: str
    status: StatusOrStr
    start_time: str
    end_time: NotRequired[str]
    metrics: NotRequired[JobMetricsDict]
    error_details: NotRequired[ErrorDetailsDict]
    output_source_config: NotRequired[list[JobOutputSourceDict]]
