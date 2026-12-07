from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .id_mapping_incremental_run_config import IdMappingIncrementalRunConfig, IdMappingIncrementalRunConfigDict
from .id_mapping_techniques import IdMappingTechniques, IdMappingTechniquesDict
from .id_mapping_workflow_input_source import IdMappingWorkflowInputSource, IdMappingWorkflowInputSourceDict
from .id_mapping_workflow_output_source import IdMappingWorkflowOutputSource, IdMappingWorkflowOutputSourceDict


class IdmappingworkflowsRequest(SdkBaseModel):
    workflow_name: str = Field(alias="workflowName")
    """The name of the workflow. There can't be multiple IdMappingWorkflows with the same name."""

    description: Optional[str] = UNSET
    """A description of the workflow."""

    input_source_config: list[IdMappingWorkflowInputSource] = Field(alias="inputSourceConfig")
    """A list of InputSource objects, which have the fields InputSourceARN and SchemaName."""

    output_source_config: Optional[list[IdMappingWorkflowOutputSource]] = Field(
        default=UNSET, alias="outputSourceConfig"
    )
    """A list of IdMappingWorkflowOutputSource objects, each of which contains fields outputS3Path and KMSArn."""

    id_mapping_techniques: IdMappingTechniques = Field(alias="idMappingTechniques")
    incremental_run_config: Optional[IdMappingIncrementalRunConfig] = Field(default=UNSET, alias="incrementalRunConfig")
    role_arn: Optional[str] = Field(default=UNSET, alias="roleArn")
    """The Amazon Resource Name (ARN) of the IAM role. Entity Resolution assumes this role to create resources on your
    behalf as part of workflow execution."""

    tags: Optional[dict[str, str]] = UNSET
    """The tags used to organize, track, or control access for this resource."""


class IdmappingworkflowsRequestDict(TypedDict):
    workflow_name: str
    description: NotRequired[str]
    input_source_config: list[IdMappingWorkflowInputSourceDict]
    output_source_config: NotRequired[list[IdMappingWorkflowOutputSourceDict]]
    id_mapping_techniques: IdMappingTechniquesDict
    incremental_run_config: NotRequired[IdMappingIncrementalRunConfigDict]
    role_arn: NotRequired[str]
    tags: NotRequired[dict[str, str]]
