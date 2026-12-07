from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ExceedsLimitExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET
    quota_name: Optional[str] = Field(default=UNSET, alias="quotaName")
    """The name of the quota that has been breached."""

    quota_value: Optional[int] = Field(default=UNSET, alias="quotaValue")
    """The current quota value for the customers."""


class ExceedsLimitExceptionErrorDict(TypedDict):
    message: NotRequired[str]
    quota_name: NotRequired[str]
    quota_value: NotRequired[int]
