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
from ..errors.create_id_mapping_workflow_error import (
    CreateIdMappingWorkflowErrorBody,
    create_id_mapping_workflow_error_mapper,
)
from ..errors.delete_id_mapping_workflow_error import (
    DeleteIdMappingWorkflowErrorBody,
    delete_id_mapping_workflow_error_mapper,
)
from ..errors.get_id_mapping_workflow_error import GetIdMappingWorkflowErrorBody, get_id_mapping_workflow_error_mapper
from ..errors.list_id_mapping_workflows_error import (
    ListIdMappingWorkflowsErrorBody,
    list_id_mapping_workflows_error_mapper,
)
from ..errors.update_id_mapping_workflow_error import (
    UpdateIdMappingWorkflowErrorBody,
    update_id_mapping_workflow_error_mapper,
)
from ..models.create_id_mapping_workflow_output import CreateIdMappingWorkflowOutput
from ..models.delete_id_mapping_workflow_output import DeleteIdMappingWorkflowOutput
from ..models.get_id_mapping_workflow_output import GetIdMappingWorkflowOutput
from ..models.idmappingworkflows_request import IdmappingworkflowsRequest, IdmappingworkflowsRequestDict
from ..models.idmappingworkflows_request_update_id_mapping_workflow import (
    IdmappingworkflowsRequestUpdateIdMappingWorkflow,
    IdmappingworkflowsRequestUpdateIdMappingWorkflowDict,
)
from ..models.list_id_mapping_workflows_output import ListIdMappingWorkflowsOutput
from ..models.update_id_mapping_workflow_output import UpdateIdMappingWorkflowOutput
from ..server.server import Server


class Idmappingworkflows:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = IdmappingworkflowsWithRawResponse(client, server, auth)

    def create_id_mapping_workflow(
        self,
        *,
        body: IdmappingworkflowsRequest | IdmappingworkflowsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateIdMappingWorkflowOutput:
        """Creates an IdMappingWorkflow object which stores the configuration of the data processing job to be run. Each
        IdMappingWorkflow must have a unique workflow name. To modify an existing workflow, use the
        UpdateIdMappingWorkflow API. Incremental processing is not supported for ID mapping workflows.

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
        return unwrap(self._with_raw_response.create_id_mapping_workflow(body=body, request_options=request_options))

    def delete_id_mapping_workflow(
        self, workflow_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DeleteIdMappingWorkflowOutput:
        """Deletes the IdMappingWorkflow with a given name. This operation returns a ResourceNotFoundException if a
        workflow with the given name does not exist.

        Args:
            workflow_name: The name of the workflow to be deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; ValidationException InternalServerException
                ResourceNotFoundException ThrottlingException ``error`` is ``ConflictException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_id_mapping_workflow(workflow_name, request_options=request_options)
        )

    def get_id_mapping_workflow(
        self, workflow_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetIdMappingWorkflowOutput:
        """Returns the IdMappingWorkflow with a given name, if it exists.

        Args:
            workflow_name: The name of the workflow.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_id_mapping_workflow(workflow_name, request_options=request_options))

    def list_id_mapping_workflows(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListIdMappingWorkflowsOutput:
        """Returns a list of all the IdMappingWorkflows that have been created for an Amazon Web Services account.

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
            self._with_raw_response.list_id_mapping_workflows(
                next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    def update_id_mapping_workflow(
        self,
        workflow_name: str,
        *,
        body: (
            IdmappingworkflowsRequestUpdateIdMappingWorkflow
            | IdmappingworkflowsRequestUpdateIdMappingWorkflowDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateIdMappingWorkflowOutput:
        """Updates an existing IdMappingWorkflow. This method is identical to CreateIdMappingWorkflow, except it uses an
        HTTP PUT request instead of a POST request, and the IdMappingWorkflow must already exist for the method to
        succeed. Incremental processing is not supported for ID mapping workflows.

        Args:
            workflow_name: The name of the workflow.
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
            self._with_raw_response.update_id_mapping_workflow(
                workflow_name, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> IdmappingworkflowsWithRawResponse:
        return self._with_raw_response


class AsyncIdmappingworkflows:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncIdmappingworkflowsWithRawResponse(client, server, auth)

    async def create_id_mapping_workflow(
        self,
        *,
        body: IdmappingworkflowsRequest | IdmappingworkflowsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateIdMappingWorkflowOutput:
        """Creates an IdMappingWorkflow object which stores the configuration of the data processing job to be run. Each
        IdMappingWorkflow must have a unique workflow name. To modify an existing workflow, use the
        UpdateIdMappingWorkflow API. Incremental processing is not supported for ID mapping workflows.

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
        return unwrap(
            await self._with_raw_response.create_id_mapping_workflow(body=body, request_options=request_options)
        )

    async def delete_id_mapping_workflow(
        self, workflow_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DeleteIdMappingWorkflowOutput:
        """Deletes the IdMappingWorkflow with a given name. This operation returns a ResourceNotFoundException if a
        workflow with the given name does not exist.

        Args:
            workflow_name: The name of the workflow to be deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; ValidationException InternalServerException
                ResourceNotFoundException ThrottlingException ``error`` is ``ConflictException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_id_mapping_workflow(workflow_name, request_options=request_options)
        )

    async def get_id_mapping_workflow(
        self, workflow_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetIdMappingWorkflowOutput:
        """Returns the IdMappingWorkflow with a given name, if it exists.

        Args:
            workflow_name: The name of the workflow.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_id_mapping_workflow(workflow_name, request_options=request_options)
        )

    async def list_id_mapping_workflows(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListIdMappingWorkflowsOutput:
        """Returns a list of all the IdMappingWorkflows that have been created for an Amazon Web Services account.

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
            await self._with_raw_response.list_id_mapping_workflows(
                next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    async def update_id_mapping_workflow(
        self,
        workflow_name: str,
        *,
        body: (
            IdmappingworkflowsRequestUpdateIdMappingWorkflow
            | IdmappingworkflowsRequestUpdateIdMappingWorkflowDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateIdMappingWorkflowOutput:
        """Updates an existing IdMappingWorkflow. This method is identical to CreateIdMappingWorkflow, except it uses an
        HTTP PUT request instead of a POST request, and the IdMappingWorkflow must already exist for the method to
        succeed. Incremental processing is not supported for ID mapping workflows.

        Args:
            workflow_name: The name of the workflow.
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
            await self._with_raw_response.update_id_mapping_workflow(
                workflow_name, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncIdmappingworkflowsWithRawResponse:
        return self._with_raw_response


class IdmappingworkflowsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_id_mapping_workflow(
        self,
        *,
        body: IdmappingworkflowsRequest | IdmappingworkflowsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateIdMappingWorkflowOutput, CreateIdMappingWorkflowErrorBody]:
        """Creates an IdMappingWorkflow object which stores the configuration of the data processing job to be run. Each
        IdMappingWorkflow must have a unique workflow name. To modify an existing workflow, use the
        UpdateIdMappingWorkflow API. Incremental processing is not supported for ID mapping workflows.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/idmappingworkflows"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[IdmappingworkflowsRequest | IdmappingworkflowsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateIdMappingWorkflowOutput],
            error_mapper=create_id_mapping_workflow_error_mapper,
            request_options=request_options,
        )

    def delete_id_mapping_workflow(
        self, workflow_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteIdMappingWorkflowOutput, DeleteIdMappingWorkflowErrorBody]:
        """Deletes the IdMappingWorkflow with a given name. This operation returns a ResourceNotFoundException if a
        workflow with the given name does not exist.

        Args:
            workflow_name: The name of the workflow to be deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/idmappingworkflows/{workflowName}"),
            path_params=[param[str]("workflowName", workflow_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteIdMappingWorkflowOutput],
            error_mapper=delete_id_mapping_workflow_error_mapper,
            request_options=request_options,
        )

    def get_id_mapping_workflow(
        self, workflow_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetIdMappingWorkflowOutput, GetIdMappingWorkflowErrorBody]:
        """Returns the IdMappingWorkflow with a given name, if it exists.

        Args:
            workflow_name: The name of the workflow.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/idmappingworkflows/{workflowName}"),
            path_params=[param[str]("workflowName", workflow_name)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetIdMappingWorkflowOutput],
            error_mapper=get_id_mapping_workflow_error_mapper,
            request_options=request_options,
        )

    def list_id_mapping_workflows(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListIdMappingWorkflowsOutput, ListIdMappingWorkflowsErrorBody]:
        """Returns a list of all the IdMappingWorkflows that have been created for an Amazon Web Services account.

        Args:
            next_token: The pagination token from the previous API call.
            max_results: The maximum number of objects returned per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/idmappingworkflows"),
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListIdMappingWorkflowsOutput],
            error_mapper=list_id_mapping_workflows_error_mapper,
            request_options=request_options,
        )

    def update_id_mapping_workflow(
        self,
        workflow_name: str,
        *,
        body: (
            IdmappingworkflowsRequestUpdateIdMappingWorkflow
            | IdmappingworkflowsRequestUpdateIdMappingWorkflowDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateIdMappingWorkflowOutput, UpdateIdMappingWorkflowErrorBody]:
        """Updates an existing IdMappingWorkflow. This method is identical to CreateIdMappingWorkflow, except it uses an
        HTTP PUT request instead of a POST request, and the IdMappingWorkflow must already exist for the method to
        succeed. Incremental processing is not supported for ID mapping workflows.

        Args:
            workflow_name: The name of the workflow.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/idmappingworkflows/{workflowName}"),
            path_params=[param[str]("workflowName", workflow_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    IdmappingworkflowsRequestUpdateIdMappingWorkflow
                    | IdmappingworkflowsRequestUpdateIdMappingWorkflowDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateIdMappingWorkflowOutput],
            error_mapper=update_id_mapping_workflow_error_mapper,
            request_options=request_options,
        )


class AsyncIdmappingworkflowsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_id_mapping_workflow(
        self,
        *,
        body: IdmappingworkflowsRequest | IdmappingworkflowsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateIdMappingWorkflowOutput, CreateIdMappingWorkflowErrorBody]:
        """Creates an IdMappingWorkflow object which stores the configuration of the data processing job to be run. Each
        IdMappingWorkflow must have a unique workflow name. To modify an existing workflow, use the
        UpdateIdMappingWorkflow API. Incremental processing is not supported for ID mapping workflows.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/idmappingworkflows"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[IdmappingworkflowsRequest | IdmappingworkflowsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateIdMappingWorkflowOutput],
            error_mapper=create_id_mapping_workflow_error_mapper,
            request_options=request_options,
        )

    async def delete_id_mapping_workflow(
        self, workflow_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteIdMappingWorkflowOutput, DeleteIdMappingWorkflowErrorBody]:
        """Deletes the IdMappingWorkflow with a given name. This operation returns a ResourceNotFoundException if a
        workflow with the given name does not exist.

        Args:
            workflow_name: The name of the workflow to be deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/idmappingworkflows/{workflowName}"),
            path_params=[param[str]("workflowName", workflow_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteIdMappingWorkflowOutput],
            error_mapper=delete_id_mapping_workflow_error_mapper,
            request_options=request_options,
        )

    async def get_id_mapping_workflow(
        self, workflow_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetIdMappingWorkflowOutput, GetIdMappingWorkflowErrorBody]:
        """Returns the IdMappingWorkflow with a given name, if it exists.

        Args:
            workflow_name: The name of the workflow.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/idmappingworkflows/{workflowName}"),
            path_params=[param[str]("workflowName", workflow_name)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetIdMappingWorkflowOutput],
            error_mapper=get_id_mapping_workflow_error_mapper,
            request_options=request_options,
        )

    async def list_id_mapping_workflows(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListIdMappingWorkflowsOutput, ListIdMappingWorkflowsErrorBody]:
        """Returns a list of all the IdMappingWorkflows that have been created for an Amazon Web Services account.

        Args:
            next_token: The pagination token from the previous API call.
            max_results: The maximum number of objects returned per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/idmappingworkflows"),
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListIdMappingWorkflowsOutput],
            error_mapper=list_id_mapping_workflows_error_mapper,
            request_options=request_options,
        )

    async def update_id_mapping_workflow(
        self,
        workflow_name: str,
        *,
        body: (
            IdmappingworkflowsRequestUpdateIdMappingWorkflow
            | IdmappingworkflowsRequestUpdateIdMappingWorkflowDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateIdMappingWorkflowOutput, UpdateIdMappingWorkflowErrorBody]:
        """Updates an existing IdMappingWorkflow. This method is identical to CreateIdMappingWorkflow, except it uses an
        HTTP PUT request instead of a POST request, and the IdMappingWorkflow must already exist for the method to
        succeed. Incremental processing is not supported for ID mapping workflows.

        Args:
            workflow_name: The name of the workflow.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/idmappingworkflows/{workflowName}"),
            path_params=[param[str]("workflowName", workflow_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    IdmappingworkflowsRequestUpdateIdMappingWorkflow
                    | IdmappingworkflowsRequestUpdateIdMappingWorkflowDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateIdMappingWorkflowOutput],
            error_mapper=update_id_mapping_workflow_error_mapper,
            request_options=request_options,
        )
