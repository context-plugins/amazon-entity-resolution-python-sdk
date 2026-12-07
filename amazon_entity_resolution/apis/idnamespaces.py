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
from ..errors.create_id_namespace_error import CreateIdNamespaceErrorBody, create_id_namespace_error_mapper
from ..errors.delete_id_namespace_error import DeleteIdNamespaceErrorBody, delete_id_namespace_error_mapper
from ..errors.get_id_namespace_error import GetIdNamespaceErrorBody, get_id_namespace_error_mapper
from ..errors.list_id_namespaces_error import ListIdNamespacesErrorBody, list_id_namespaces_error_mapper
from ..errors.update_id_namespace_error import UpdateIdNamespaceErrorBody, update_id_namespace_error_mapper
from ..models.create_id_namespace_output import CreateIdNamespaceOutput
from ..models.delete_id_namespace_output import DeleteIdNamespaceOutput
from ..models.get_id_namespace_output import GetIdNamespaceOutput
from ..models.idnamespaces_request import IdnamespacesRequest, IdnamespacesRequestDict
from ..models.idnamespaces_request_update_id_namespace import (
    IdnamespacesRequestUpdateIdNamespace,
    IdnamespacesRequestUpdateIdNamespaceDict,
)
from ..models.list_id_namespaces_output import ListIdNamespacesOutput
from ..models.update_id_namespace_output import UpdateIdNamespaceOutput
from ..server.server import Server


class Idnamespaces:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = IdnamespacesWithRawResponse(client, server, auth)

    def create_id_namespace(
        self,
        *,
        body: IdnamespacesRequest | IdnamespacesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateIdNamespaceOutput:
        """Creates an ID namespace object which will help customers provide metadata explaining their dataset and how to
        use it. Each ID namespace must have a unique name. To modify an existing ID namespace, use the UpdateIdNamespace
        API.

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
        return unwrap(self._with_raw_response.create_id_namespace(body=body, request_options=request_options))

    def delete_id_namespace(
        self, id_namespace_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DeleteIdNamespaceOutput:
        """Deletes the IdNamespace with a given name. This operation returns a ResourceNotFoundException if an ID
        namespace with the given name does not exist.

        Args:
            id_namespace_name: The name of the ID namespace.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.delete_id_namespace(id_namespace_name, request_options=request_options))

    def get_id_namespace(
        self, id_namespace_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetIdNamespaceOutput:
        """Returns the IdNamespace with a given name, if it exists.

        Args:
            id_namespace_name: The name of the ID namespace.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_id_namespace(id_namespace_name, request_options=request_options))

    def list_id_namespaces(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListIdNamespacesOutput:
        """Returns a list of all ID namespaces.

        Args:
            next_token: The pagination token from the previous API call.
            max_results: The maximum number of IdNamespace objects returned per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.list_id_namespaces(
                next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    def update_id_namespace(
        self,
        id_namespace_name: str,
        *,
        body: IdnamespacesRequestUpdateIdNamespace | IdnamespacesRequestUpdateIdNamespaceDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateIdNamespaceOutput:
        """Updates an existing ID namespace.

        Args:
            id_namespace_name: The name of the ID namespace.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.update_id_namespace(id_namespace_name, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> IdnamespacesWithRawResponse:
        return self._with_raw_response


class AsyncIdnamespaces:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncIdnamespacesWithRawResponse(client, server, auth)

    async def create_id_namespace(
        self,
        *,
        body: IdnamespacesRequest | IdnamespacesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateIdNamespaceOutput:
        """Creates an ID namespace object which will help customers provide metadata explaining their dataset and how to
        use it. Each ID namespace must have a unique name. To modify an existing ID namespace, use the UpdateIdNamespace
        API.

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
        return unwrap(await self._with_raw_response.create_id_namespace(body=body, request_options=request_options))

    async def delete_id_namespace(
        self, id_namespace_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DeleteIdNamespaceOutput:
        """Deletes the IdNamespace with a given name. This operation returns a ResourceNotFoundException if an ID
        namespace with the given name does not exist.

        Args:
            id_namespace_name: The name of the ID namespace.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_id_namespace(id_namespace_name, request_options=request_options)
        )

    async def get_id_namespace(
        self, id_namespace_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetIdNamespaceOutput:
        """Returns the IdNamespace with a given name, if it exists.

        Args:
            id_namespace_name: The name of the ID namespace.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_id_namespace(id_namespace_name, request_options=request_options)
        )

    async def list_id_namespaces(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListIdNamespacesOutput:
        """Returns a list of all ID namespaces.

        Args:
            next_token: The pagination token from the previous API call.
            max_results: The maximum number of IdNamespace objects returned per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.list_id_namespaces(
                next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    async def update_id_namespace(
        self,
        id_namespace_name: str,
        *,
        body: IdnamespacesRequestUpdateIdNamespace | IdnamespacesRequestUpdateIdNamespaceDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateIdNamespaceOutput:
        """Updates an existing ID namespace.

        Args:
            id_namespace_name: The name of the ID namespace.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_id_namespace(
                id_namespace_name, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncIdnamespacesWithRawResponse:
        return self._with_raw_response


class IdnamespacesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_id_namespace(
        self,
        *,
        body: IdnamespacesRequest | IdnamespacesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateIdNamespaceOutput, CreateIdNamespaceErrorBody]:
        """Creates an ID namespace object which will help customers provide metadata explaining their dataset and how to
        use it. Each ID namespace must have a unique name. To modify an existing ID namespace, use the UpdateIdNamespace
        API.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/idnamespaces"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[IdnamespacesRequest | IdnamespacesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateIdNamespaceOutput],
            error_mapper=create_id_namespace_error_mapper,
            request_options=request_options,
        )

    def delete_id_namespace(
        self, id_namespace_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteIdNamespaceOutput, DeleteIdNamespaceErrorBody]:
        """Deletes the IdNamespace with a given name. This operation returns a ResourceNotFoundException if an ID
        namespace with the given name does not exist.

        Args:
            id_namespace_name: The name of the ID namespace.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/idnamespaces/{idNamespaceName}"),
            path_params=[param[str]("idNamespaceName", id_namespace_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteIdNamespaceOutput],
            error_mapper=delete_id_namespace_error_mapper,
            request_options=request_options,
        )

    def get_id_namespace(
        self, id_namespace_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetIdNamespaceOutput, GetIdNamespaceErrorBody]:
        """Returns the IdNamespace with a given name, if it exists.

        Args:
            id_namespace_name: The name of the ID namespace.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/idnamespaces/{idNamespaceName}"),
            path_params=[param[str]("idNamespaceName", id_namespace_name)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetIdNamespaceOutput],
            error_mapper=get_id_namespace_error_mapper,
            request_options=request_options,
        )

    def list_id_namespaces(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListIdNamespacesOutput, ListIdNamespacesErrorBody]:
        """Returns a list of all ID namespaces.

        Args:
            next_token: The pagination token from the previous API call.
            max_results: The maximum number of IdNamespace objects returned per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/idnamespaces"),
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListIdNamespacesOutput],
            error_mapper=list_id_namespaces_error_mapper,
            request_options=request_options,
        )

    def update_id_namespace(
        self,
        id_namespace_name: str,
        *,
        body: IdnamespacesRequestUpdateIdNamespace | IdnamespacesRequestUpdateIdNamespaceDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateIdNamespaceOutput, UpdateIdNamespaceErrorBody]:
        """Updates an existing ID namespace.

        Args:
            id_namespace_name: The name of the ID namespace.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/idnamespaces/{idNamespaceName}"),
            path_params=[param[str]("idNamespaceName", id_namespace_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[IdnamespacesRequestUpdateIdNamespace | IdnamespacesRequestUpdateIdNamespaceDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateIdNamespaceOutput],
            error_mapper=update_id_namespace_error_mapper,
            request_options=request_options,
        )


class AsyncIdnamespacesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_id_namespace(
        self,
        *,
        body: IdnamespacesRequest | IdnamespacesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateIdNamespaceOutput, CreateIdNamespaceErrorBody]:
        """Creates an ID namespace object which will help customers provide metadata explaining their dataset and how to
        use it. Each ID namespace must have a unique name. To modify an existing ID namespace, use the UpdateIdNamespace
        API.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/idnamespaces"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[IdnamespacesRequest | IdnamespacesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateIdNamespaceOutput],
            error_mapper=create_id_namespace_error_mapper,
            request_options=request_options,
        )

    async def delete_id_namespace(
        self, id_namespace_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteIdNamespaceOutput, DeleteIdNamespaceErrorBody]:
        """Deletes the IdNamespace with a given name. This operation returns a ResourceNotFoundException if an ID
        namespace with the given name does not exist.

        Args:
            id_namespace_name: The name of the ID namespace.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/idnamespaces/{idNamespaceName}"),
            path_params=[param[str]("idNamespaceName", id_namespace_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteIdNamespaceOutput],
            error_mapper=delete_id_namespace_error_mapper,
            request_options=request_options,
        )

    async def get_id_namespace(
        self, id_namespace_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetIdNamespaceOutput, GetIdNamespaceErrorBody]:
        """Returns the IdNamespace with a given name, if it exists.

        Args:
            id_namespace_name: The name of the ID namespace.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/idnamespaces/{idNamespaceName}"),
            path_params=[param[str]("idNamespaceName", id_namespace_name)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetIdNamespaceOutput],
            error_mapper=get_id_namespace_error_mapper,
            request_options=request_options,
        )

    async def list_id_namespaces(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListIdNamespacesOutput, ListIdNamespacesErrorBody]:
        """Returns a list of all ID namespaces.

        Args:
            next_token: The pagination token from the previous API call.
            max_results: The maximum number of IdNamespace objects returned per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/idnamespaces"),
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListIdNamespacesOutput],
            error_mapper=list_id_namespaces_error_mapper,
            request_options=request_options,
        )

    async def update_id_namespace(
        self,
        id_namespace_name: str,
        *,
        body: IdnamespacesRequestUpdateIdNamespace | IdnamespacesRequestUpdateIdNamespaceDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateIdNamespaceOutput, UpdateIdNamespaceErrorBody]:
        """Updates an existing ID namespace.

        Args:
            id_namespace_name: The name of the ID namespace.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/idnamespaces/{idNamespaceName}"),
            path_params=[param[str]("idNamespaceName", id_namespace_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[IdnamespacesRequestUpdateIdNamespace | IdnamespacesRequestUpdateIdNamespaceDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateIdNamespaceOutput],
            error_mapper=update_id_namespace_error_mapper,
            request_options=request_options,
        )
