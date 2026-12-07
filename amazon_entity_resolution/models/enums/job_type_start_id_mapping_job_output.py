from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class JobTypeStartIdMappingJobOutput(str, Enum):
    """The job type for the started ID mapping job. A value of INCREMENTAL indicates that only new or changed data was
    processed since the last job run. This is the default job type if the workflow was created with an
    incrementalRunConfig. A value of BATCH indicates that all data was processed from the input source, regardless of
    previous job runs. This is the default job type if the workflow wasn't created with an incrementalRunConfig. A value
    of DELETE_ONLY indicates that only deletion requests from BatchDeleteUniqueIds were processed."""

    BATCH = "BATCH"
    INCREMENTAL = "INCREMENTAL"
    DELETE_ONLY = "DELETE_ONLY"

    __str__ = str.__str__


JobTypeStartIdMappingJobOutputOrStr: TypeAlias = Annotated[
    JobTypeStartIdMappingJobOutput | str, open_enum_validator(JobTypeStartIdMappingJobOutput)
]
