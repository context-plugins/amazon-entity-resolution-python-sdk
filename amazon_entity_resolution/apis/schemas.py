from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.create_schema_mapping_error import CreateSchemaMappingErrorBody, create_schema_mapping_error_mapper
from ..errors.delete_schema_mapping_error import DeleteSchemaMappingErrorBody, delete_schema_mapping_error_mapper
from ..errors.get_schema_mapping_error import GetSchemaMappingErrorBody, get_schema_mapping_error_mapper
from ..errors.list_schema_mappings_error import ListSchemaMappingsErrorBody, list_schema_mappings_error_mapper
from ..errors.update_schema_mapping_error import UpdateSchemaMappingErrorBody, update_schema_mapping_error_mapper
from ..models.create_schema_mapping_output import CreateSchemaMappingOutput
from ..models.delete_schema_mapping_output import DeleteSchemaMappingOutput
from ..models.get_schema_mapping_output import GetSchemaMappingOutput
from ..models.list_schema_mappings_output import ListSchemaMappingsOutput
from ..models.schemas_request import SchemasRequest, SchemasRequestDict
from ..models.schemas_request_update_schema_mapping import (
    SchemasRequestUpdateSchemaMapping,
    SchemasRequestUpdateSchemaMappingDict,
)
from ..models.update_schema_mapping_output import UpdateSchemaMappingOutput
from ..server.server import Server


class Schemas:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = SchemasWithRawResponse(client, server, auth)

    def create_schema_mapping(
        self,
        *,
        body: SchemasRequest | SchemasRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateSchemaMappingOutput:
        """Creates a schema mapping, which defines the schema of the input customer records table. The SchemaMapping
        also provides Entity Resolution with some metadata about the table, such as the attribute types of the columns
        and which columns to match on.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; ValidationException ExceedsLimitException
                InternalServerException ThrottlingException ``error`` is ``ConflictException | ExceedsLimitException |
                AccessDeniedException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.create_schema_mapping(body=body, request_options=request_options))

    def delete_schema_mapping(
        self, schema_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DeleteSchemaMappingOutput:
        """Deletes the SchemaMapping with a given name. This operation returns a ResourceNotFoundException if a schema
        with the given name does not exist. This operation will fail if there is a MatchingWorkflow object that
        references the SchemaMapping in the workflow's InputSourceConfig.

        Args:
            schema_name: The name of the schema to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; ValidationException InternalServerException
                ResourceNotFoundException ThrottlingException ``error`` is ``ConflictException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.delete_schema_mapping(schema_name, request_options=request_options))

    def get_schema_mapping(
        self, schema_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetSchemaMappingOutput:
        """Returns the SchemaMapping of a given name.

        Args:
            schema_name: The name of the schema to be retrieved.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_schema_mapping(schema_name, request_options=request_options))

    def list_schema_mappings(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListSchemaMappingsOutput:
        """Returns a list of all the SchemaMappings that have been created for an Amazon Web Services account.

        Args:
            next_token: The pagination token from the previous API call.
            max_results: The maximum number of objects returned per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.list_schema_mappings(
                next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    def update_schema_mapping(
        self,
        schema_name: str,
        *,
        body: SchemasRequestUpdateSchemaMapping | SchemasRequestUpdateSchemaMappingDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateSchemaMappingOutput:
        """Updates a schema mapping. A schema is immutable if it is being used by a workflow. Therefore, you can't
        update a schema mapping if it's associated with a workflow.

        Args:
            schema_name: The name of the schema. There can't be multiple SchemaMappings with the same name.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; ValidationException InternalServerException
                ResourceNotFoundException ThrottlingException ``error`` is ``ConflictException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.update_schema_mapping(schema_name, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> SchemasWithRawResponse:
        return self._with_raw_response


class AsyncSchemas:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncSchemasWithRawResponse(client, server, auth)

    async def create_schema_mapping(
        self,
        *,
        body: SchemasRequest | SchemasRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateSchemaMappingOutput:
        """Creates a schema mapping, which defines the schema of the input customer records table. The SchemaMapping
        also provides Entity Resolution with some metadata about the table, such as the attribute types of the columns
        and which columns to match on.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; ValidationException ExceedsLimitException
                InternalServerException ThrottlingException ``error`` is ``ConflictException | ExceedsLimitException |
                AccessDeniedException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.create_schema_mapping(body=body, request_options=request_options))

    async def delete_schema_mapping(
        self, schema_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DeleteSchemaMappingOutput:
        """Deletes the SchemaMapping with a given name. This operation returns a ResourceNotFoundException if a schema
        with the given name does not exist. This operation will fail if there is a MatchingWorkflow object that
        references the SchemaMapping in the workflow's InputSourceConfig.

        Args:
            schema_name: The name of the schema to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; ValidationException InternalServerException
                ResourceNotFoundException ThrottlingException ``error`` is ``ConflictException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.delete_schema_mapping(schema_name, request_options=request_options))

    async def get_schema_mapping(
        self, schema_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetSchemaMappingOutput:
        """Returns the SchemaMapping of a given name.

        Args:
            schema_name: The name of the schema to be retrieved.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.get_schema_mapping(schema_name, request_options=request_options))

    async def list_schema_mappings(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListSchemaMappingsOutput:
        """Returns a list of all the SchemaMappings that have been created for an Amazon Web Services account.

        Args:
            next_token: The pagination token from the previous API call.
            max_results: The maximum number of objects returned per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.list_schema_mappings(
                next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    async def update_schema_mapping(
        self,
        schema_name: str,
        *,
        body: SchemasRequestUpdateSchemaMapping | SchemasRequestUpdateSchemaMappingDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateSchemaMappingOutput:
        """Updates a schema mapping. A schema is immutable if it is being used by a workflow. Therefore, you can't
        update a schema mapping if it's associated with a workflow.

        Args:
            schema_name: The name of the schema. There can't be multiple SchemaMappings with the same name.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; ValidationException InternalServerException
                ResourceNotFoundException ThrottlingException ``error`` is ``ConflictException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_schema_mapping(schema_name, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncSchemasWithRawResponse:
        return self._with_raw_response


class SchemasWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_schema_mapping(
        self,
        *,
        body: SchemasRequest | SchemasRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateSchemaMappingOutput, CreateSchemaMappingErrorBody]:
        """Creates a schema mapping, which defines the schema of the input customer records table. The SchemaMapping
        also provides Entity Resolution with some metadata about the table, such as the attribute types of the columns
        and which columns to match on.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/schemas"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[SchemasRequest | SchemasRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateSchemaMappingOutput],
            error_mapper=create_schema_mapping_error_mapper,
            request_options=request_options,
        )

    def delete_schema_mapping(
        self, schema_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteSchemaMappingOutput, DeleteSchemaMappingErrorBody]:
        """Deletes the SchemaMapping with a given name. This operation returns a ResourceNotFoundException if a schema
        with the given name does not exist. This operation will fail if there is a MatchingWorkflow object that
        references the SchemaMapping in the workflow's InputSourceConfig.

        Args:
            schema_name: The name of the schema to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/schemas/{schemaName}"),
            path_params=[param[str]("schemaName", schema_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteSchemaMappingOutput],
            error_mapper=delete_schema_mapping_error_mapper,
            request_options=request_options,
        )

    def get_schema_mapping(
        self, schema_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetSchemaMappingOutput, GetSchemaMappingErrorBody]:
        """Returns the SchemaMapping of a given name.

        Args:
            schema_name: The name of the schema to be retrieved.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/schemas/{schemaName}"),
            path_params=[param[str]("schemaName", schema_name)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetSchemaMappingOutput],
            error_mapper=get_schema_mapping_error_mapper,
            request_options=request_options,
        )

    def list_schema_mappings(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListSchemaMappingsOutput, ListSchemaMappingsErrorBody]:
        """Returns a list of all the SchemaMappings that have been created for an Amazon Web Services account.

        Args:
            next_token: The pagination token from the previous API call.
            max_results: The maximum number of objects returned per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/schemas"),
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListSchemaMappingsOutput],
            error_mapper=list_schema_mappings_error_mapper,
            request_options=request_options,
        )

    def update_schema_mapping(
        self,
        schema_name: str,
        *,
        body: SchemasRequestUpdateSchemaMapping | SchemasRequestUpdateSchemaMappingDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateSchemaMappingOutput, UpdateSchemaMappingErrorBody]:
        """Updates a schema mapping. A schema is immutable if it is being used by a workflow. Therefore, you can't
        update a schema mapping if it's associated with a workflow.

        Args:
            schema_name: The name of the schema. There can't be multiple SchemaMappings with the same name.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/schemas/{schemaName}"),
            path_params=[param[str]("schemaName", schema_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[SchemasRequestUpdateSchemaMapping | SchemasRequestUpdateSchemaMappingDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateSchemaMappingOutput],
            error_mapper=update_schema_mapping_error_mapper,
            request_options=request_options,
        )


class AsyncSchemasWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_schema_mapping(
        self,
        *,
        body: SchemasRequest | SchemasRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateSchemaMappingOutput, CreateSchemaMappingErrorBody]:
        """Creates a schema mapping, which defines the schema of the input customer records table. The SchemaMapping
        also provides Entity Resolution with some metadata about the table, such as the attribute types of the columns
        and which columns to match on.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/schemas"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[SchemasRequest | SchemasRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateSchemaMappingOutput],
            error_mapper=create_schema_mapping_error_mapper,
            request_options=request_options,
        )

    async def delete_schema_mapping(
        self, schema_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteSchemaMappingOutput, DeleteSchemaMappingErrorBody]:
        """Deletes the SchemaMapping with a given name. This operation returns a ResourceNotFoundException if a schema
        with the given name does not exist. This operation will fail if there is a MatchingWorkflow object that
        references the SchemaMapping in the workflow's InputSourceConfig.

        Args:
            schema_name: The name of the schema to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/schemas/{schemaName}"),
            path_params=[param[str]("schemaName", schema_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteSchemaMappingOutput],
            error_mapper=delete_schema_mapping_error_mapper,
            request_options=request_options,
        )

    async def get_schema_mapping(
        self, schema_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetSchemaMappingOutput, GetSchemaMappingErrorBody]:
        """Returns the SchemaMapping of a given name.

        Args:
            schema_name: The name of the schema to be retrieved.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/schemas/{schemaName}"),
            path_params=[param[str]("schemaName", schema_name)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetSchemaMappingOutput],
            error_mapper=get_schema_mapping_error_mapper,
            request_options=request_options,
        )

    async def list_schema_mappings(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListSchemaMappingsOutput, ListSchemaMappingsErrorBody]:
        """Returns a list of all the SchemaMappings that have been created for an Amazon Web Services account.

        Args:
            next_token: The pagination token from the previous API call.
            max_results: The maximum number of objects returned per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/schemas"),
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListSchemaMappingsOutput],
            error_mapper=list_schema_mappings_error_mapper,
            request_options=request_options,
        )

    async def update_schema_mapping(
        self,
        schema_name: str,
        *,
        body: SchemasRequestUpdateSchemaMapping | SchemasRequestUpdateSchemaMappingDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateSchemaMappingOutput, UpdateSchemaMappingErrorBody]:
        """Updates a schema mapping. A schema is immutable if it is being used by a workflow. Therefore, you can't
        update a schema mapping if it's associated with a workflow.

        Args:
            schema_name: The name of the schema. There can't be multiple SchemaMappings with the same name.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/schemas/{schemaName}"),
            path_params=[param[str]("schemaName", schema_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[SchemasRequestUpdateSchemaMapping | SchemasRequestUpdateSchemaMappingDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateSchemaMappingOutput],
            error_mapper=update_schema_mapping_error_mapper,
            request_options=request_options,
        )
