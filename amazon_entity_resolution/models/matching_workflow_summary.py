from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.resolution_type_matching_workflow_summary import ResolutionTypeMatchingWorkflowSummaryOrStr


class MatchingWorkflowSummary(SdkBaseModel):
    workflow_name: str = Field(alias="workflowName")
    """The name of the workflow."""

    workflow_arn: str = Field(alias="workflowArn")
    """The ARN (Amazon Resource Name) that Entity Resolution generated for the MatchingWorkflow."""

    created_at: str = Field(alias="createdAt")
    """The timestamp of when the workflow was created."""

    updated_at: str = Field(alias="updatedAt")
    """The timestamp of when the workflow was last updated."""

    resolution_type: ResolutionTypeMatchingWorkflowSummaryOrStr = Field(alias="resolutionType")
    """The method that has been specified for data matching, either using matching provided by Entity Resolution or
    through a provider service."""


class MatchingWorkflowSummaryDict(TypedDict):
    workflow_name: str
    workflow_arn: str
    created_at: str
    updated_at: str
    resolution_type: ResolutionTypeMatchingWorkflowSummaryOrStr
