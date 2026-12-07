from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PoliciesRequestPutPolicy(SdkBaseModel):
    token: Optional[str] = UNSET
    """A unique identifier for the current revision of the policy."""

    policy: str
    """The resource-based policy. If you set the value of the effect parameter in the policy to Deny for the PutPolicy
    operation, you must also set the value of the effect parameter to Deny for the AddPolicyStatement operation."""


class PoliciesRequestPutPolicyDict(TypedDict):
    token: NotRequired[str]
    policy: str
