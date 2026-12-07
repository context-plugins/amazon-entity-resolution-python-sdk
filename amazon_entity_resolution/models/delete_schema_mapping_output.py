from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteSchemaMappingOutput(SdkBaseModel):
    message: str
    """A successful operation message."""


class DeleteSchemaMappingOutputDict(TypedDict):
    message: str
