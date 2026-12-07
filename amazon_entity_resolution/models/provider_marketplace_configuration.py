from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ProviderMarketplaceConfiguration(SdkBaseModel):
    data_set_id: str = Field(alias="dataSetId")
    """The dataset ID on Data Exchange."""

    revision_id: str = Field(alias="revisionId")
    """The revision ID on Data Exchange."""

    asset_id: str = Field(alias="assetId")
    """The asset ID on Data Exchange."""

    listing_id: str = Field(alias="listingId")
    """The listing ID on Data Exchange."""


class ProviderMarketplaceConfigurationDict(TypedDict):
    data_set_id: str
    revision_id: str
    asset_id: str
    listing_id: str
