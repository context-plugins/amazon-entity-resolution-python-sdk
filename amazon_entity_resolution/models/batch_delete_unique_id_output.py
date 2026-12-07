from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .delete_unique_id_error import DeleteUniqueIdError, DeleteUniqueIdErrorDict
from .deleted_unique_id import DeletedUniqueId, DeletedUniqueIdDict
from .enums.status_aws_entity_resolution_operations_api import StatusAwsEntityResolutionOperationsApiOrStr


class BatchDeleteUniqueIdOutput(SdkBaseModel):
    status: StatusAwsEntityResolutionOperationsApiOrStr
    """The status of the batch delete unique ID operation."""

    errors: list[DeleteUniqueIdError]
    """The errors from deleting multiple unique IDs."""

    deleted: list[DeletedUniqueId]
    """The unique IDs that were deleted."""

    disconnected_unique_ids: list[str] = Field(alias="disconnectedUniqueIds")
    """The unique IDs that were disconnected."""


class BatchDeleteUniqueIdOutputDict(TypedDict):
    status: StatusAwsEntityResolutionOperationsApiOrStr
    errors: list[DeleteUniqueIdErrorDict]
    deleted: list[DeletedUniqueIdDict]
    disconnected_unique_ids: list[str]
