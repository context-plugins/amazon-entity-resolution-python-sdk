from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .matching_workflow_summary import MatchingWorkflowSummary, MatchingWorkflowSummaryDict


class ListMatchingWorkflowsOutput(SdkBaseModel):
    workflow_summaries: Optional[list[MatchingWorkflowSummary]] = Field(default=UNSET, alias="workflowSummaries")
    """A list of MatchingWorkflowSummary objects, each of which contain the fields workflowName, workflowArn,
    resolutionType, createdAt, and updatedAt."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The pagination token from the previous API call."""


class ListMatchingWorkflowsOutputDict(TypedDict):
    workflow_summaries: NotRequired[list[MatchingWorkflowSummaryDict]]
    next_token: NotRequired[str]
