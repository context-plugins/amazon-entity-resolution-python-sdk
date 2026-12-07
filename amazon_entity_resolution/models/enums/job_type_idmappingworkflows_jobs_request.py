from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class JobTypeIdmappingworkflowsJobsRequest(str, Enum):
    """The job type for the ID mapping job. If the jobType value is set to INCREMENTAL, only new or changed data is
    processed since the last job run. This is the default value if the CreateIdMappingWorkflow API is configured with an
    incrementalRunConfig. If the jobType value is set to BATCH, all data is processed from the input source, regardless
    of previous job runs. This is the default value if the CreateIdMappingWorkflow API isn't configured with an
    incrementalRunConfig. If the jobType value is set to DELETE_ONLY, only deletion requests from BatchDeleteUniqueIds
    are processed."""

    BATCH = "BATCH"
    INCREMENTAL = "INCREMENTAL"
    DELETE_ONLY = "DELETE_ONLY"

    __str__ = str.__str__


JobTypeIdmappingworkflowsJobsRequestOrStr: TypeAlias = Annotated[
    JobTypeIdmappingworkflowsJobsRequest | str, open_enum_validator(JobTypeIdmappingworkflowsJobsRequest)
]
