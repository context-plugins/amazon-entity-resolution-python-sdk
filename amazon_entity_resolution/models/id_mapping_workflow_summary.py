from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class IdMappingWorkflowSummary(SdkBaseModel):
    workflow_name: str = Field(alias="workflowName")
    """The name of the workflow."""

    workflow_arn: str = Field(alias="workflowArn")
    """The ARN (Amazon Resource Name) that Entity Resolution generated for the IdMappingWorkflow."""

    created_at: str = Field(alias="createdAt")
    """The timestamp of when the workflow was created."""

    updated_at: str = Field(alias="updatedAt")
    """The timestamp of when the workflow was last updated."""


class IdMappingWorkflowSummaryDict(TypedDict):
    workflow_name: str
    workflow_arn: str
    created_at: str
    updated_at: str
