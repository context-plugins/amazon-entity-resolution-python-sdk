from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class OutputAttribute(SdkBaseModel):
    name: str
    """A name of a column to be written to the output. This must be an InputField name in the schema mapping."""

    hashed: Optional[bool] = UNSET
    """Enables the ability to hash the column values in the output."""


class OutputAttributeDict(TypedDict):
    name: str
    hashed: NotRequired[bool]
