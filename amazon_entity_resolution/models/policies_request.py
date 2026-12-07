from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.effect import EffectOrStr


class PoliciesRequest(SdkBaseModel):
    effect: EffectOrStr
    """Determines whether the permissions specified in the policy are to be allowed (Allow) or denied (Deny). If you set
    the value of the effect parameter to Deny for the AddPolicyStatement operation, you must also set the value of the
    effect parameter in the policy to Deny for the PutPolicy operation."""

    action: list[str]
    """The action that the principal can use on the resource. For example, entityresolution:GetIdMappingJob,
    entityresolution:GetMatchingJob."""

    principal: list[str]
    """The Amazon Web Services service or Amazon Web Services account that can access the resource defined as ARN."""

    condition: Optional[str] = UNSET
    """A set of condition keys that you can use in key policies."""


class PoliciesRequestDict(TypedDict):
    effect: EffectOrStr
    action: list[str]
    principal: list[str]
    condition: NotRequired[str]
