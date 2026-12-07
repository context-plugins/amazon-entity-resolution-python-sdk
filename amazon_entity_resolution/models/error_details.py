from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ErrorDetails(SdkBaseModel):
    error_message: Optional[str] = Field(default=UNSET, alias="errorMessage")
    """The error message from the job, if there is one."""


class ErrorDetailsDict(TypedDict):
    error_message: NotRequired[str]
