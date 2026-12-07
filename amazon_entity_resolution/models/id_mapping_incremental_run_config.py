from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.incremental_run_type import IncrementalRunTypeOrStr


class IdMappingIncrementalRunConfig(SdkBaseModel):
    incremental_run_type: Optional[IncrementalRunTypeOrStr] = Field(default=UNSET, alias="incrementalRunType")
    """The incremental run type for an ID mapping workflow. It takes only one value: ON_DEMAND. This setting runs the ID
    mapping workflow when it's manually triggered through the StartIdMappingJob API."""


class IdMappingIncrementalRunConfigDict(TypedDict):
    incremental_run_type: NotRequired[IncrementalRunTypeOrStr]
