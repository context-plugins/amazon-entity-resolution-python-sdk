from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class RuleCondition(SdkBaseModel):
    rule_name: str = Field(alias="ruleName")
    """A name for the matching rule. For example: Rule1"""

    condition: str
    """A statement that specifies the conditions for a matching rule. If your data is accurate, use an Exact matching
    function: Exact or ExactManyToMany. If your data has variations in spelling or pronunciation, use a Fuzzy matching
    function: Cosine, Levenshtein, or Soundex. Use operators if you want to combine (AND), separate (OR), or group
    matching functions (...). For example: (Cosine(a, 10) AND Exact(b, true)) OR ExactManyToMany(c, d)"""


class RuleConditionDict(TypedDict):
    rule_name: str
    condition: str
