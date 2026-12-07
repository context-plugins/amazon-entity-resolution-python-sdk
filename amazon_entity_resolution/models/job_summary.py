from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status import StatusOrStr


class JobSummary(SdkBaseModel):
    job_id: str = Field(alias="jobId")
    """The ID of the job."""

    status: StatusOrStr
    """The current status of the job."""

    start_time: str = Field(alias="startTime")
    """The time at which the job was started."""

    end_time: Optional[str] = Field(default=UNSET, alias="endTime")
    """The time at which the job has finished."""


class JobSummaryDict(TypedDict):
    job_id: str
    status: StatusOrStr
    start_time: str
    end_time: NotRequired[str]
