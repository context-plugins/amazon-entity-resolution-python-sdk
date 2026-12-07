from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ListTagsForResourceOutput(SdkBaseModel):
    tags: dict[str, str]
    """The tags used to organize, track, or control access for this resource."""


class ListTagsForResourceOutputDict(TypedDict):
    tags: dict[str, str]
