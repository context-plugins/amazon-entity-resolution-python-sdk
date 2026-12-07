from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AddPolicyStatementOutput(SdkBaseModel):
    arn: str
    """The Amazon Resource Name (ARN) of the resource that will be accessed by the principal."""

    token: str
    """A unique identifier for the current revision of the policy."""

    policy: Optional[str] = UNSET
    """The resource-based policy."""


class AddPolicyStatementOutputDict(TypedDict):
    arn: str
    token: str
    policy: NotRequired[str]
