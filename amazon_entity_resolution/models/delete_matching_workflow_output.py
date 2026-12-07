from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteMatchingWorkflowOutput(SdkBaseModel):
    message: str
    """A successful operation message."""


class DeleteMatchingWorkflowOutputDict(TypedDict):
    message: str
