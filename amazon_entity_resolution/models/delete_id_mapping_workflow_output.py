from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteIdMappingWorkflowOutput(SdkBaseModel):
    message: str
    """A successful operation message."""


class DeleteIdMappingWorkflowOutputDict(TypedDict):
    message: str
