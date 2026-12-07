from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.internal_server_exception import InternalServerException
from ..models.resource_not_found_exception import ResourceNotFoundException
from ..models.validation_exception import ValidationException

BatchDeleteUniqueIdErrorBody: TypeAlias = (
    ValidationException | ResourceNotFoundException | InternalServerException | RawError
)


@dataclass(frozen=True, slots=True)
class _BatchDeleteUniqueIdError:
    def map(self, status_code: int, content: bytes) -> BatchDeleteUniqueIdErrorBody:
        match status_code:
            case 400:
                return decode_json[ValidationException](content)
            case 404:
                return decode_json[ResourceNotFoundException](content)
            case 500:
                return decode_json[InternalServerException](content)
            case _:
                return RawError(status_code, content)


batch_delete_unique_id_error_mapper: Final[ErrorMapper[BatchDeleteUniqueIdErrorBody]] = _BatchDeleteUniqueIdError()
