from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .id_mapping_incremental_run_config import IdMappingIncrementalRunConfig, IdMappingIncrementalRunConfigDict
from .id_mapping_techniques import IdMappingTechniques, IdMappingTechniquesDict
from .id_mapping_workflow_input_source import IdMappingWorkflowInputSource, IdMappingWorkflowInputSourceDict
from .id_mapping_workflow_output_source import IdMappingWorkflowOutputSource, IdMappingWorkflowOutputSourceDict


class GetIdMappingWorkflowOutput(SdkBaseModel):
    workflow_name: str = Field(alias="workflowName")
    """The name of the workflow."""

    workflow_arn: str = Field(alias="workflowArn")
    """The ARN (Amazon Resource Name) that Entity Resolution generated for the IdMappingWorkflow ."""

    description: Optional[str] = UNSET
    """A description of the workflow."""

    input_source_config: list[IdMappingWorkflowInputSource] = Field(alias="inputSourceConfig")
    """A list of InputSource objects, which have the fields InputSourceARN and SchemaName."""

    output_source_config: Optional[list[IdMappingWorkflowOutputSource]] = Field(
        default=UNSET, alias="outputSourceConfig"
    )
    """A list of OutputSource objects, each of which contains fields outputS3Path and KMSArn."""

    id_mapping_techniques: IdMappingTechniques = Field(alias="idMappingTechniques")
    created_at: str = Field(alias="createdAt")
    """The timestamp of when the workflow was created."""

    updated_at: str = Field(alias="updatedAt")
    """The timestamp of when the workflow was last updated."""

    incremental_run_config: Optional[IdMappingIncrementalRunConfig] = Field(default=UNSET, alias="incrementalRunConfig")
    role_arn: Optional[str] = Field(default=UNSET, alias="roleArn")
    """The Amazon Resource Name (ARN) of the IAM role. Entity Resolution assumes this role to access Amazon Web Services
    resources on your behalf."""

    tags: Optional[dict[str, str]] = UNSET
    """The tags used to organize, track, or control access for this resource."""


class GetIdMappingWorkflowOutputDict(TypedDict):
    workflow_name: str
    workflow_arn: str
    description: NotRequired[str]
    input_source_config: list[IdMappingWorkflowInputSourceDict]
    output_source_config: NotRequired[list[IdMappingWorkflowOutputSourceDict]]
    id_mapping_techniques: IdMappingTechniquesDict
    created_at: str
    updated_at: str
    incremental_run_config: NotRequired[IdMappingIncrementalRunConfigDict]
    role_arn: NotRequired[str]
    tags: NotRequired[dict[str, str]]
