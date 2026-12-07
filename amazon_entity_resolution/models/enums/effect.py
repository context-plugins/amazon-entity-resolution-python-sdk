from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Effect(str, Enum):
    """Determines whether the permissions specified in the policy are to be allowed (Allow) or denied (Deny). If you set
    the value of the effect parameter to Deny for the AddPolicyStatement operation, you must also set the value of the
    effect parameter in the policy to Deny for the PutPolicy operation."""

    ALLOW = "Allow"
    DENY = "Deny"

    __str__ = str.__str__


EffectOrStr: TypeAlias = Annotated[Effect | str, open_enum_validator(Effect)]
