from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.job_type_idmappingworkflows_jobs_request import JobTypeIdmappingworkflowsJobsRequestOrStr
from .id_mapping_job_output_source import IdMappingJobOutputSource, IdMappingJobOutputSourceDict


class IdmappingworkflowsJobsRequest(SdkBaseModel):
    output_source_config: Optional[list[IdMappingJobOutputSource]] = Field(default=UNSET, alias="outputSourceConfig")
    """A list of OutputSource objects."""

    job_type: Optional[JobTypeIdmappingworkflowsJobsRequestOrStr] = Field(default=UNSET, alias="jobType")
    """The job type for the ID mapping job. If the jobType value is set to INCREMENTAL, only new or changed data is
    processed since the last job run. This is the default value if the CreateIdMappingWorkflow API is configured with an
    incrementalRunConfig. If the jobType value is set to BATCH, all data is processed from the input source, regardless
    of previous job runs. This is the default value if the CreateIdMappingWorkflow API isn't configured with an
    incrementalRunConfig. If the jobType value is set to DELETE_ONLY, only deletion requests from BatchDeleteUniqueIds
    are processed."""


class IdmappingworkflowsJobsRequestDict(TypedDict):
    output_source_config: NotRequired[list[IdMappingJobOutputSourceDict]]
    job_type: NotRequired[JobTypeIdmappingworkflowsJobsRequestOrStr]
