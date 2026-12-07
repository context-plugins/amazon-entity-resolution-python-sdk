from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.id_mapping_type import IdMappingTypeOrStr


class IdNamespaceIdMappingWorkflowMetadata(SdkBaseModel):
    id_mapping_type: IdMappingTypeOrStr = Field(alias="idMappingType")
    """The type of ID mapping."""


class IdNamespaceIdMappingWorkflowMetadataDict(TypedDict):
    id_mapping_type: IdMappingTypeOrStr
