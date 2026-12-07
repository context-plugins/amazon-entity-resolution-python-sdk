from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_id_namespace_summary import TypeIdNamespaceSummaryOrStr
from .id_namespace_id_mapping_workflow_metadata import (
    IdNamespaceIdMappingWorkflowMetadata,
    IdNamespaceIdMappingWorkflowMetadataDict,
)


class IdNamespaceSummary(SdkBaseModel):
    id_namespace_name: str = Field(alias="idNamespaceName")
    """The name of the ID namespace."""

    id_namespace_arn: str = Field(alias="idNamespaceArn")
    """The Amazon Resource Name (ARN) of the ID namespace."""

    description: Optional[str] = UNSET
    """The description of the ID namespace."""

    id_mapping_workflow_properties: Optional[list[IdNamespaceIdMappingWorkflowMetadata]] = Field(
        default=UNSET, alias="idMappingWorkflowProperties"
    )
    """An object which defines any additional configurations required by the ID mapping workflow."""

    type_: TypeIdNamespaceSummaryOrStr = Field(alias="type")
    """The type of ID namespace. There are two types: SOURCE and TARGET. The SOURCE contains configurations for sourceId
    data that will be processed in an ID mapping workflow. The TARGET contains a configuration of targetId which all
    sourceIds will resolve to."""

    created_at: str = Field(alias="createdAt")
    """The timestamp of when the ID namespace was created."""

    updated_at: str = Field(alias="updatedAt")
    """The timestamp of when the ID namespace was last updated."""


class IdNamespaceSummaryDict(TypedDict):
    id_namespace_name: str
    id_namespace_arn: str
    description: NotRequired[str]
    id_mapping_workflow_properties: NotRequired[list[IdNamespaceIdMappingWorkflowMetadataDict]]
    type_: TypeIdNamespaceSummaryOrStr
    created_at: str
    updated_at: str
