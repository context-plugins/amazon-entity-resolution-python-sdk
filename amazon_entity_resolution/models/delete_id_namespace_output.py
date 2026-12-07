from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteIdNamespaceOutput(SdkBaseModel):
    message: str
    """A successful operation message."""


class DeleteIdNamespaceOutputDict(TypedDict):
    message: str
