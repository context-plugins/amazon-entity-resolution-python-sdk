from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_aws_entity_resolution_idnamespaces_api import TypeAwsEntityResolutionIdnamespacesApiOrStr
from .id_namespace_id_mapping_workflow_properties import (
    IdNamespaceIdMappingWorkflowProperties,
    IdNamespaceIdMappingWorkflowPropertiesDict,
)
from .id_namespace_input_source import IdNamespaceInputSource, IdNamespaceInputSourceDict


class CreateIdNamespaceOutput(SdkBaseModel):
    id_namespace_name: str = Field(alias="idNamespaceName")
    """The name of the ID namespace."""

    id_namespace_arn: str = Field(alias="idNamespaceArn")
    """The Amazon Resource Name (ARN) of the ID namespace."""

    description: Optional[str] = UNSET
    """The description of the ID namespace."""

    input_source_config: Optional[list[IdNamespaceInputSource]] = Field(default=UNSET, alias="inputSourceConfig")
    """A list of InputSource objects, which have the fields InputSourceARN and SchemaName."""

    id_mapping_workflow_properties: Optional[list[IdNamespaceIdMappingWorkflowProperties]] = Field(
        default=UNSET, alias="idMappingWorkflowProperties"
    )
    """Determines the properties of IdMappingWorkflow where this IdNamespace can be used as a Source or a Target."""

    type_: TypeAwsEntityResolutionIdnamespacesApiOrStr = Field(alias="type")
    """The type of ID namespace. There are two types: SOURCE and TARGET. The SOURCE contains configurations for sourceId
    data that will be processed in an ID mapping workflow. The TARGET contains a configuration of targetId to which all
    sourceIds will resolve to."""

    role_arn: Optional[str] = Field(default=UNSET, alias="roleArn")
    """The Amazon Resource Name (ARN) of the IAM role. Entity Resolution assumes this role to access the resources
    defined in inputSourceConfig on your behalf as part of the workflow run."""

    created_at: str = Field(alias="createdAt")
    """The timestamp of when the ID namespace was created."""

    updated_at: str = Field(alias="updatedAt")
    """The timestamp of when the ID namespace was last updated."""

    tags: Optional[dict[str, str]] = UNSET
    """The tags used to organize, track, or control access for this resource."""


class CreateIdNamespaceOutputDict(TypedDict):
    id_namespace_name: str
    id_namespace_arn: str
    description: NotRequired[str]
    input_source_config: NotRequired[list[IdNamespaceInputSourceDict]]
    id_mapping_workflow_properties: NotRequired[list[IdNamespaceIdMappingWorkflowPropertiesDict]]
    type_: TypeAwsEntityResolutionIdnamespacesApiOrStr
    role_arn: NotRequired[str]
    created_at: str
    updated_at: str
    tags: NotRequired[dict[str, str]]
