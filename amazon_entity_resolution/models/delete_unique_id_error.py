from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.error_type import ErrorTypeOrStr


class DeleteUniqueIdError(SdkBaseModel):
    unique_id: str = Field(alias="uniqueId")
    """The unique ID that couldn't be deleted."""

    error_type: ErrorTypeOrStr = Field(alias="errorType")
    """The error type for the delete unique ID operation. The SERVICE_ERROR value indicates that an internal
    service-side problem occurred during the deletion operation. The VALIDATION_ERROR value indicates that the deletion
    operation couldn't complete because of invalid input parameters or data."""


class DeleteUniqueIdErrorDict(TypedDict):
    unique_id: str
    error_type: ErrorTypeOrStr
