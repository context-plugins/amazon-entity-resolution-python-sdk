from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeletePolicyStatementOutput(SdkBaseModel):
    arn: str
    """The ARN of the resource for which the policy need to be deleted."""

    token: str
    """A unique identifier for the deleted policy."""

    policy: Optional[str] = UNSET
    """The resource-based policy."""


class DeletePolicyStatementOutputDict(TypedDict):
    arn: str
    token: str
    policy: NotRequired[str]
