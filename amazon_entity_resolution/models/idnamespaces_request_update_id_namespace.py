from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .id_namespace_id_mapping_workflow_properties import (
    IdNamespaceIdMappingWorkflowProperties,
    IdNamespaceIdMappingWorkflowPropertiesDict,
)
from .id_namespace_input_source import IdNamespaceInputSource, IdNamespaceInputSourceDict


class IdnamespacesRequestUpdateIdNamespace(SdkBaseModel):
    description: Optional[str] = UNSET
    """The description of the ID namespace."""

    input_source_config: Optional[list[IdNamespaceInputSource]] = Field(default=UNSET, alias="inputSourceConfig")
    """A list of InputSource objects, which have the fields InputSourceARN and SchemaName."""

    id_mapping_workflow_properties: Optional[list[IdNamespaceIdMappingWorkflowProperties]] = Field(
        default=UNSET, alias="idMappingWorkflowProperties"
    )
    """Determines the properties of IdMappingWorkflow where this IdNamespace can be used as a Source or a Target."""

    role_arn: Optional[str] = Field(default=UNSET, alias="roleArn")
    """The Amazon Resource Name (ARN) of the IAM role. Entity Resolution assumes this role to access the resources
    defined in this IdNamespace on your behalf as part of a workflow run."""


class IdnamespacesRequestUpdateIdNamespaceDict(TypedDict):
    description: NotRequired[str]
    input_source_config: NotRequired[list[IdNamespaceInputSourceDict]]
    id_mapping_workflow_properties: NotRequired[list[IdNamespaceIdMappingWorkflowPropertiesDict]]
    role_arn: NotRequired[str]
