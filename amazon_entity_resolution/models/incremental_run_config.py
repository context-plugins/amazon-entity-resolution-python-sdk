from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.incremental_run_type_aws_entity_resolution_matchingworkflows_api import (
    IncrementalRunTypeAwsEntityResolutionMatchingworkflowsApiOrStr,
)


class IncrementalRunConfig(SdkBaseModel):
    incremental_run_type: Optional[IncrementalRunTypeAwsEntityResolutionMatchingworkflowsApiOrStr] = Field(
        default=UNSET, alias="incrementalRunType"
    )
    """The type of incremental run. The only valid value is IMMEDIATE. This appears as "Automatic" in the console. For
    workflows where resolutionType is PROVIDER, incremental processing is not supported."""


class IncrementalRunConfigDict(TypedDict):
    incremental_run_type: NotRequired[IncrementalRunTypeAwsEntityResolutionMatchingworkflowsApiOrStr]
