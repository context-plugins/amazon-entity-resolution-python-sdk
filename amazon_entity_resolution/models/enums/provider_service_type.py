from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ProviderServiceType(str, Enum):
    """The type of provider service."""

    ASSIGNMENT = "ASSIGNMENT"
    ID_MAPPING = "ID_MAPPING"

    __str__ = str.__str__


ProviderServiceTypeOrStr: TypeAlias = Annotated[ProviderServiceType | str, open_enum_validator(ProviderServiceType)]
