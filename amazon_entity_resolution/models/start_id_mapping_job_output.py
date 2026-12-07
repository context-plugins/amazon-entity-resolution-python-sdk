from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.job_type_start_id_mapping_job_output import JobTypeStartIdMappingJobOutputOrStr
from .id_mapping_job_output_source import IdMappingJobOutputSource, IdMappingJobOutputSourceDict


class StartIdMappingJobOutput(SdkBaseModel):
    job_id: str = Field(alias="jobId")
    """The ID of the job."""

    output_source_config: Optional[list[IdMappingJobOutputSource]] = Field(default=UNSET, alias="outputSourceConfig")
    """A list of OutputSource objects."""

    job_type: Optional[JobTypeStartIdMappingJobOutputOrStr] = Field(default=UNSET, alias="jobType")
    """The job type for the started ID mapping job. A value of INCREMENTAL indicates that only new or changed data was
    processed since the last job run. This is the default job type if the workflow was created with an
    incrementalRunConfig. A value of BATCH indicates that all data was processed from the input source, regardless of
    previous job runs. This is the default job type if the workflow wasn't created with an incrementalRunConfig. A value
    of DELETE_ONLY indicates that only deletion requests from BatchDeleteUniqueIds were processed."""


class StartIdMappingJobOutputDict(TypedDict):
    job_id: str
    output_source_config: NotRequired[list[IdMappingJobOutputSourceDict]]
    job_type: NotRequired[JobTypeStartIdMappingJobOutputOrStr]
