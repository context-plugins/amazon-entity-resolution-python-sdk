from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetPolicyOutput(SdkBaseModel):
    arn: str
    """The Entity Resolution resource ARN."""

    token: str
    """A unique identifier for the current revision of the policy."""

    policy: Optional[str] = UNSET
    """The resource-based policy."""


class GetPolicyOutputDict(TypedDict):
    arn: str
    token: str
    policy: NotRequired[str]
