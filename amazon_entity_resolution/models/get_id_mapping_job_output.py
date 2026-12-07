from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.job_type import JobTypeOrStr
from .enums.status import StatusOrStr
from .error_details import ErrorDetails, ErrorDetailsDict
from .id_mapping_job_metrics import IdMappingJobMetrics, IdMappingJobMetricsDict
from .id_mapping_job_output_source import IdMappingJobOutputSource, IdMappingJobOutputSourceDict


class GetIdMappingJobOutput(SdkBaseModel):
    job_id: str = Field(alias="jobId")
    """The ID of the job."""

    status: StatusOrStr
    """The current status of the job."""

    start_time: str = Field(alias="startTime")
    """The time at which the job was started."""

    end_time: Optional[str] = Field(default=UNSET, alias="endTime")
    """The time at which the job has finished."""

    metrics: Optional[IdMappingJobMetrics] = UNSET
    error_details: Optional[ErrorDetails] = Field(default=UNSET, alias="errorDetails")
    output_source_config: Optional[list[IdMappingJobOutputSource]] = Field(default=UNSET, alias="outputSourceConfig")
    """A list of OutputSource objects."""

    job_type: Optional[JobTypeOrStr] = Field(default=UNSET, alias="jobType")
    """The job type of the ID mapping job. A value of INCREMENTAL indicates that only new or changed data was processed
    since the last job run. This is the default job type if the workflow was created with an incrementalRunConfig. A
    value of BATCH indicates that all data was processed from the input source, regardless of previous job runs. This is
    the default job type if the workflow wasn't created with an incrementalRunConfig. A value of DELETE_ONLY indicates
    that only deletion requests from BatchDeleteUniqueIds were processed."""


class GetIdMappingJobOutputDict(TypedDict):
    job_id: str
    status: StatusOrStr
    start_time: str
    end_time: NotRequired[str]
    metrics: NotRequired[IdMappingJobMetricsDict]
    error_details: NotRequired[ErrorDetailsDict]
    output_source_config: NotRequired[list[IdMappingJobOutputSourceDict]]
    job_type: NotRequired[JobTypeOrStr]
