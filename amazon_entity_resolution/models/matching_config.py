from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class MatchingConfig(SdkBaseModel):
    enable_transitive_matching: Optional[bool] = Field(default=UNSET, alias="enableTransitiveMatching")
    """Enables transitive matching for the rule-based matching workflow. When enabled, records that match through
    different rules are grouped together into the same match group."""


class MatchingConfigDict(TypedDict):
    enable_transitive_matching: NotRequired[bool]
