from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .id_mapping_workflow_summary import IdMappingWorkflowSummary, IdMappingWorkflowSummaryDict


class ListIdMappingWorkflowsOutput(SdkBaseModel):
    workflow_summaries: Optional[list[IdMappingWorkflowSummary]] = Field(default=UNSET, alias="workflowSummaries")
    """A list of IdMappingWorkflowSummary objects."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The pagination token from the previous API call."""


class ListIdMappingWorkflowsOutputDict(TypedDict):
    workflow_summaries: NotRequired[list[IdMappingWorkflowSummaryDict]]
    next_token: NotRequired[str]
