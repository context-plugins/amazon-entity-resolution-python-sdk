from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeletedUniqueId(SdkBaseModel):
    unique_id: str = Field(alias="uniqueId")
    """The unique ID of the deleted item."""


class DeletedUniqueIdDict(TypedDict):
    unique_id: str
