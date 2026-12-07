from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .id_namespace_summary import IdNamespaceSummary, IdNamespaceSummaryDict


class ListIdNamespacesOutput(SdkBaseModel):
    id_namespace_summaries: Optional[list[IdNamespaceSummary]] = Field(default=UNSET, alias="idNamespaceSummaries")
    """A list of IdNamespaceSummaries objects."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The pagination token from the previous API call."""


class ListIdNamespacesOutputDict(TypedDict):
    id_namespace_summaries: NotRequired[list[IdNamespaceSummaryDict]]
    next_token: NotRequired[str]
