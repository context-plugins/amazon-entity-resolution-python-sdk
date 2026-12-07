from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .incremental_run_config import IncrementalRunConfig, IncrementalRunConfigDict
from .input_source import InputSource, InputSourceDict
from .output_source import OutputSource, OutputSourceDict
from .resolution_techniques import ResolutionTechniques, ResolutionTechniquesDict


class GetMatchingWorkflowOutput(SdkBaseModel):
    workflow_name: str = Field(alias="workflowName")
    """The name of the workflow."""

    workflow_arn: str = Field(alias="workflowArn")
    """The ARN (Amazon Resource Name) that Entity Resolution generated for the MatchingWorkflow."""

    description: Optional[str] = UNSET
    """A description of the workflow."""

    input_source_config: list[InputSource] = Field(alias="inputSourceConfig")
    """A list of InputSource objects, which have the fields InputSourceARN and SchemaName."""

    output_source_config: list[OutputSource] = Field(alias="outputSourceConfig")
    """A list of OutputSource objects, each of which contains fields outputS3Path, applyNormalization, KMSArn, and
    output."""

    resolution_techniques: ResolutionTechniques = Field(alias="resolutionTechniques")
    created_at: str = Field(alias="createdAt")
    """The timestamp of when the workflow was created."""

    updated_at: str = Field(alias="updatedAt")
    """The timestamp of when the workflow was last updated."""

    incremental_run_config: Optional[IncrementalRunConfig] = Field(default=UNSET, alias="incrementalRunConfig")
    role_arn: str = Field(alias="roleArn")
    """The Amazon Resource Name (ARN) of the IAM role. Entity Resolution assumes this role to access Amazon Web Services
    resources on your behalf."""

    tags: Optional[dict[str, str]] = UNSET
    """The tags used to organize, track, or control access for this resource."""


class GetMatchingWorkflowOutputDict(TypedDict):
    workflow_name: str
    workflow_arn: str
    description: NotRequired[str]
    input_source_config: list[InputSourceDict]
    output_source_config: list[OutputSourceDict]
    resolution_techniques: ResolutionTechniquesDict
    created_at: str
    updated_at: str
    incremental_run_config: NotRequired[IncrementalRunConfigDict]
    role_arn: str
    tags: NotRequired[dict[str, str]]
