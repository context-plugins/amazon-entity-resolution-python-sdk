from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class StartMatchingJobOutput(SdkBaseModel):
    job_id: str = Field(alias="jobId")
    """The ID of the job."""


class StartMatchingJobOutputDict(TypedDict):
    job_id: str
