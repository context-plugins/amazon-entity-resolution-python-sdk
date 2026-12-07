from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .provider_service_summary import ProviderServiceSummary, ProviderServiceSummaryDict


class ListProviderServicesOutput(SdkBaseModel):
    provider_service_summaries: Optional[list[ProviderServiceSummary]] = Field(
        default=UNSET, alias="providerServiceSummaries"
    )
    """A list of ProviderServices objects."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The pagination token from the previous API call."""


class ListProviderServicesOutputDict(TypedDict):
    provider_service_summaries: NotRequired[list[ProviderServiceSummaryDict]]
    next_token: NotRequired[str]
