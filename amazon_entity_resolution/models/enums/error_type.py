from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ErrorType(str, Enum):
    """The error type for the delete unique ID operation. The SERVICE_ERROR value indicates that an internal
    service-side problem occurred during the deletion operation. The VALIDATION_ERROR value indicates that the deletion
    operation couldn't complete because of invalid input parameters or data."""

    SERVICE_ERROR = "SERVICE_ERROR"
    VALIDATION_ERROR = "VALIDATION_ERROR"

    __str__ = str.__str__


ErrorTypeOrStr: TypeAlias = Annotated[ErrorType | str, open_enum_validator(ErrorType)]
