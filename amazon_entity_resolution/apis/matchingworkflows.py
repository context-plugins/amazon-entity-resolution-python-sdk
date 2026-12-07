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
from ..errors.create_matching_workflow_error import (
    CreateMatchingWorkflowErrorBody,
    create_matching_workflow_error_mapper,
)
from ..errors.delete_matching_workflow_error import (
    DeleteMatchingWorkflowErrorBody,
    delete_matching_workflow_error_mapper,
)
from ..errors.get_match_id_error import GetMatchIdErrorBody, get_match_id_error_mapper
from ..errors.get_matching_job2_error import GetMatchingJob2ErrorBody, get_matching_job2_error_mapper
from ..errors.get_matching_workflow_error import GetMatchingWorkflowErrorBody, get_matching_workflow_error_mapper
from ..errors.list_matching_jobs2_error import ListMatchingJobs2ErrorBody, list_matching_jobs2_error_mapper
from ..errors.list_matching_workflows_error import ListMatchingWorkflowsErrorBody, list_matching_workflows_error_mapper
from ..errors.start_matching_job2_error import StartMatchingJob2ErrorBody, start_matching_job2_error_mapper
from ..errors.update_matching_workflow_error import (
    UpdateMatchingWorkflowErrorBody,
    update_matching_workflow_error_mapper,
)
from ..models.create_matching_workflow_output import CreateMatchingWorkflowOutput
from ..models.delete_matching_workflow_output import DeleteMatchingWorkflowOutput
from ..models.get_match_id_output import GetMatchIdOutput
from ..models.get_matching_job_output import GetMatchingJobOutput
from ..models.get_matching_workflow_output import GetMatchingWorkflowOutput
from ..models.list_matching_jobs_output import ListMatchingJobsOutput
from ..models.list_matching_workflows_output import ListMatchingWorkflowsOutput
from ..models.matchingworkflows_matches_request import (
    MatchingworkflowsMatchesRequest,
    MatchingworkflowsMatchesRequestDict,
)
from ..models.matchingworkflows_request import MatchingworkflowsRequest, MatchingworkflowsRequestDict
from ..models.matchingworkflows_request_update_matching_workflow import (
    MatchingworkflowsRequestUpdateMatchingWorkflow,
    MatchingworkflowsRequestUpdateMatchingWorkflowDict,
)
from ..models.start_matching_job_output import StartMatchingJobOutput
from ..models.update_matching_workflow_output import UpdateMatchingWorkflowOutput
from ..server.server import Server


class Matchingworkflows:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = MatchingworkflowsWithRawResponse(client, server, auth)

    def create_matching_workflow(
        self,
        *,
        body: MatchingworkflowsRequest | MatchingworkflowsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateMatchingWorkflowOutput:
        """Creates a matching workflow that defines the configuration for a data processing job. The workflow name must
        be unique. To modify an existing workflow, use UpdateMatchingWorkflow. For workflows where resolutionType is
        PROVIDER, incremental processing is not supported.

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
        return unwrap(self._with_raw_response.create_matching_workflow(body=body, request_options=request_options))

    def delete_matching_workflow(
        self, workflow_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DeleteMatchingWorkflowOutput:
        """Deletes the MatchingWorkflow with a given name. This operation returns a ResourceNotFoundException if a
        workflow with the given name does not exist.

        Args:
            workflow_name: The name of the workflow to be retrieved.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; ValidationException InternalServerException
                ResourceNotFoundException ThrottlingException ``error`` is ``ConflictException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.delete_matching_workflow(workflow_name, request_options=request_options))

    def get_match_id(
        self,
        workflow_name: str,
        *,
        body: MatchingworkflowsMatchesRequest | MatchingworkflowsMatchesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetMatchIdOutput:
        """Returns the corresponding Match ID of a customer record if the record has been processed in a rule-based
        matching workflow. You can call this API as a dry run of an incremental load on the rule-based matching
        workflow.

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
        return unwrap(self._with_raw_response.get_match_id(workflow_name, body=body, request_options=request_options))

    def get_matching_job2(
        self, workflow_name: str, job_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetMatchingJobOutput:
        """Returns the status, metrics, and errors (if there are any) that are associated with a job.

        Args:
            workflow_name: The name of the workflow.
            job_id: The ID of the job.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_matching_job2(workflow_name, job_id, request_options=request_options))

    def get_matching_workflow(
        self, workflow_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetMatchingWorkflowOutput:
        """Returns the MatchingWorkflow with a given name, if it exists.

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
        return unwrap(self._with_raw_response.get_matching_workflow(workflow_name, request_options=request_options))

    def list_matching_jobs2(
        self,
        workflow_name: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListMatchingJobsOutput:
        """Lists all jobs for a given workflow.

        Args:
            workflow_name: The name of the workflow to be retrieved.
            next_token: The pagination token from the previous API call.
            max_results: The maximum number of objects returned per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_matching_jobs2(
                workflow_name, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    def list_matching_workflows(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListMatchingWorkflowsOutput:
        """Returns a list of all the MatchingWorkflows that have been created for an Amazon Web Services account.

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
            self._with_raw_response.list_matching_workflows(
                next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    def start_matching_job2(
        self, workflow_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> StartMatchingJobOutput:
        """Starts the MatchingJob of a workflow. The workflow must have previously been created using the
        CreateMatchingWorkflow endpoint.

        Args:
            workflow_name: The name of the matching job to be retrieved.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; ValidationException ExceedsLimitException
                InternalServerException ResourceNotFoundException ThrottlingException ``error`` is ``ConflictException |
                ExceedsLimitException | AccessDeniedException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.start_matching_job2(workflow_name, request_options=request_options))

    def update_matching_workflow(
        self,
        workflow_name: str,
        *,
        body: (
            MatchingworkflowsRequestUpdateMatchingWorkflow | MatchingworkflowsRequestUpdateMatchingWorkflowDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateMatchingWorkflowOutput:
        """Updates an existing matching workflow. The workflow must already exist for this operation to succeed. For
        workflows where resolutionType is PROVIDER, incremental processing is not supported.

        Args:
            workflow_name: The name of the workflow to be retrieved.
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
            self._with_raw_response.update_matching_workflow(workflow_name, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> MatchingworkflowsWithRawResponse:
        return self._with_raw_response


class AsyncMatchingworkflows:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncMatchingworkflowsWithRawResponse(client, server, auth)

    async def create_matching_workflow(
        self,
        *,
        body: MatchingworkflowsRequest | MatchingworkflowsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateMatchingWorkflowOutput:
        """Creates a matching workflow that defines the configuration for a data processing job. The workflow name must
        be unique. To modify an existing workflow, use UpdateMatchingWorkflow. For workflows where resolutionType is
        PROVIDER, incremental processing is not supported.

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
            await self._with_raw_response.create_matching_workflow(body=body, request_options=request_options)
        )

    async def delete_matching_workflow(
        self, workflow_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DeleteMatchingWorkflowOutput:
        """Deletes the MatchingWorkflow with a given name. This operation returns a ResourceNotFoundException if a
        workflow with the given name does not exist.

        Args:
            workflow_name: The name of the workflow to be retrieved.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; ValidationException InternalServerException
                ResourceNotFoundException ThrottlingException ``error`` is ``ConflictException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_matching_workflow(workflow_name, request_options=request_options)
        )

    async def get_match_id(
        self,
        workflow_name: str,
        *,
        body: MatchingworkflowsMatchesRequest | MatchingworkflowsMatchesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetMatchIdOutput:
        """Returns the corresponding Match ID of a customer record if the record has been processed in a rule-based
        matching workflow. You can call this API as a dry run of an incremental load on the rule-based matching
        workflow.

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
            await self._with_raw_response.get_match_id(workflow_name, body=body, request_options=request_options)
        )

    async def get_matching_job2(
        self, workflow_name: str, job_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetMatchingJobOutput:
        """Returns the status, metrics, and errors (if there are any) that are associated with a job.

        Args:
            workflow_name: The name of the workflow.
            job_id: The ID of the job.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_matching_job2(workflow_name, job_id, request_options=request_options)
        )

    async def get_matching_workflow(
        self, workflow_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetMatchingWorkflowOutput:
        """Returns the MatchingWorkflow with a given name, if it exists.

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
            await self._with_raw_response.get_matching_workflow(workflow_name, request_options=request_options)
        )

    async def list_matching_jobs2(
        self,
        workflow_name: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListMatchingJobsOutput:
        """Lists all jobs for a given workflow.

        Args:
            workflow_name: The name of the workflow to be retrieved.
            next_token: The pagination token from the previous API call.
            max_results: The maximum number of objects returned per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_matching_jobs2(
                workflow_name, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    async def list_matching_workflows(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListMatchingWorkflowsOutput:
        """Returns a list of all the MatchingWorkflows that have been created for an Amazon Web Services account.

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
            await self._with_raw_response.list_matching_workflows(
                next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    async def start_matching_job2(
        self, workflow_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> StartMatchingJobOutput:
        """Starts the MatchingJob of a workflow. The workflow must have previously been created using the
        CreateMatchingWorkflow endpoint.

        Args:
            workflow_name: The name of the matching job to be retrieved.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; ValidationException ExceedsLimitException
                InternalServerException ResourceNotFoundException ThrottlingException ``error`` is ``ConflictException |
                ExceedsLimitException | AccessDeniedException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.start_matching_job2(workflow_name, request_options=request_options))

    async def update_matching_workflow(
        self,
        workflow_name: str,
        *,
        body: (
            MatchingworkflowsRequestUpdateMatchingWorkflow | MatchingworkflowsRequestUpdateMatchingWorkflowDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateMatchingWorkflowOutput:
        """Updates an existing matching workflow. The workflow must already exist for this operation to succeed. For
        workflows where resolutionType is PROVIDER, incremental processing is not supported.

        Args:
            workflow_name: The name of the workflow to be retrieved.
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
            await self._with_raw_response.update_matching_workflow(
                workflow_name, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncMatchingworkflowsWithRawResponse:
        return self._with_raw_response


class MatchingworkflowsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_matching_workflow(
        self,
        *,
        body: MatchingworkflowsRequest | MatchingworkflowsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateMatchingWorkflowOutput, CreateMatchingWorkflowErrorBody]:
        """Creates a matching workflow that defines the configuration for a data processing job. The workflow name must
        be unique. To modify an existing workflow, use UpdateMatchingWorkflow. For workflows where resolutionType is
        PROVIDER, incremental processing is not supported.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/matchingworkflows"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MatchingworkflowsRequest | MatchingworkflowsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateMatchingWorkflowOutput],
            error_mapper=create_matching_workflow_error_mapper,
            request_options=request_options,
        )

    def delete_matching_workflow(
        self, workflow_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteMatchingWorkflowOutput, DeleteMatchingWorkflowErrorBody]:
        """Deletes the MatchingWorkflow with a given name. This operation returns a ResourceNotFoundException if a
        workflow with the given name does not exist.

        Args:
            workflow_name: The name of the workflow to be retrieved.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/matchingworkflows/{workflowName}"),
            path_params=[param[str]("workflowName", workflow_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteMatchingWorkflowOutput],
            error_mapper=delete_matching_workflow_error_mapper,
            request_options=request_options,
        )

    def get_match_id(
        self,
        workflow_name: str,
        *,
        body: MatchingworkflowsMatchesRequest | MatchingworkflowsMatchesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetMatchIdOutput, GetMatchIdErrorBody]:
        """Returns the corresponding Match ID of a customer record if the record has been processed in a rule-based
        matching workflow. You can call this API as a dry run of an incremental load on the rule-based matching
        workflow.

        Args:
            workflow_name: The name of the workflow.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/matchingworkflows/{workflowName}/matches"),
            path_params=[param[str]("workflowName", workflow_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MatchingworkflowsMatchesRequest | MatchingworkflowsMatchesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetMatchIdOutput],
            error_mapper=get_match_id_error_mapper,
            request_options=request_options,
        )

    def get_matching_job2(
        self, workflow_name: str, job_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetMatchingJobOutput, GetMatchingJob2ErrorBody]:
        """Returns the status, metrics, and errors (if there are any) that are associated with a job.

        Args:
            workflow_name: The name of the workflow.
            job_id: The ID of the job.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/matchingworkflows/{workflowName}/jobs/{jobId}"),
            path_params=[param[str]("workflowName", workflow_name), param[str]("jobId", job_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetMatchingJobOutput],
            error_mapper=get_matching_job2_error_mapper,
            request_options=request_options,
        )

    def get_matching_workflow(
        self, workflow_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetMatchingWorkflowOutput, GetMatchingWorkflowErrorBody]:
        """Returns the MatchingWorkflow with a given name, if it exists.

        Args:
            workflow_name: The name of the workflow.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/matchingworkflows/{workflowName}"),
            path_params=[param[str]("workflowName", workflow_name)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetMatchingWorkflowOutput],
            error_mapper=get_matching_workflow_error_mapper,
            request_options=request_options,
        )

    def list_matching_jobs2(
        self,
        workflow_name: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListMatchingJobsOutput, ListMatchingJobs2ErrorBody]:
        """Lists all jobs for a given workflow.

        Args:
            workflow_name: The name of the workflow to be retrieved.
            next_token: The pagination token from the previous API call.
            max_results: The maximum number of objects returned per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/matchingworkflows/{workflowName}/jobs"),
            path_params=[param[str]("workflowName", workflow_name)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListMatchingJobsOutput],
            error_mapper=list_matching_jobs2_error_mapper,
            request_options=request_options,
        )

    def list_matching_workflows(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListMatchingWorkflowsOutput, ListMatchingWorkflowsErrorBody]:
        """Returns a list of all the MatchingWorkflows that have been created for an Amazon Web Services account.

        Args:
            next_token: The pagination token from the previous API call.
            max_results: The maximum number of objects returned per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/matchingworkflows"),
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListMatchingWorkflowsOutput],
            error_mapper=list_matching_workflows_error_mapper,
            request_options=request_options,
        )

    def start_matching_job2(
        self, workflow_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[StartMatchingJobOutput, StartMatchingJob2ErrorBody]:
        """Starts the MatchingJob of a workflow. The workflow must have previously been created using the
        CreateMatchingWorkflow endpoint.

        Args:
            workflow_name: The name of the matching job to be retrieved.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/matchingworkflows/{workflowName}/jobs"),
            path_params=[param[str]("workflowName", workflow_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StartMatchingJobOutput],
            error_mapper=start_matching_job2_error_mapper,
            request_options=request_options,
        )

    def update_matching_workflow(
        self,
        workflow_name: str,
        *,
        body: (
            MatchingworkflowsRequestUpdateMatchingWorkflow | MatchingworkflowsRequestUpdateMatchingWorkflowDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateMatchingWorkflowOutput, UpdateMatchingWorkflowErrorBody]:
        """Updates an existing matching workflow. The workflow must already exist for this operation to succeed. For
        workflows where resolutionType is PROVIDER, incremental processing is not supported.

        Args:
            workflow_name: The name of the workflow to be retrieved.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/matchingworkflows/{workflowName}"),
            path_params=[param[str]("workflowName", workflow_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    MatchingworkflowsRequestUpdateMatchingWorkflow
                    | MatchingworkflowsRequestUpdateMatchingWorkflowDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateMatchingWorkflowOutput],
            error_mapper=update_matching_workflow_error_mapper,
            request_options=request_options,
        )


class AsyncMatchingworkflowsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_matching_workflow(
        self,
        *,
        body: MatchingworkflowsRequest | MatchingworkflowsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateMatchingWorkflowOutput, CreateMatchingWorkflowErrorBody]:
        """Creates a matching workflow that defines the configuration for a data processing job. The workflow name must
        be unique. To modify an existing workflow, use UpdateMatchingWorkflow. For workflows where resolutionType is
        PROVIDER, incremental processing is not supported.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/matchingworkflows"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MatchingworkflowsRequest | MatchingworkflowsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateMatchingWorkflowOutput],
            error_mapper=create_matching_workflow_error_mapper,
            request_options=request_options,
        )

    async def delete_matching_workflow(
        self, workflow_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteMatchingWorkflowOutput, DeleteMatchingWorkflowErrorBody]:
        """Deletes the MatchingWorkflow with a given name. This operation returns a ResourceNotFoundException if a
        workflow with the given name does not exist.

        Args:
            workflow_name: The name of the workflow to be retrieved.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/matchingworkflows/{workflowName}"),
            path_params=[param[str]("workflowName", workflow_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteMatchingWorkflowOutput],
            error_mapper=delete_matching_workflow_error_mapper,
            request_options=request_options,
        )

    async def get_match_id(
        self,
        workflow_name: str,
        *,
        body: MatchingworkflowsMatchesRequest | MatchingworkflowsMatchesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetMatchIdOutput, GetMatchIdErrorBody]:
        """Returns the corresponding Match ID of a customer record if the record has been processed in a rule-based
        matching workflow. You can call this API as a dry run of an incremental load on the rule-based matching
        workflow.

        Args:
            workflow_name: The name of the workflow.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/matchingworkflows/{workflowName}/matches"),
            path_params=[param[str]("workflowName", workflow_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MatchingworkflowsMatchesRequest | MatchingworkflowsMatchesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetMatchIdOutput],
            error_mapper=get_match_id_error_mapper,
            request_options=request_options,
        )

    async def get_matching_job2(
        self, workflow_name: str, job_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetMatchingJobOutput, GetMatchingJob2ErrorBody]:
        """Returns the status, metrics, and errors (if there are any) that are associated with a job.

        Args:
            workflow_name: The name of the workflow.
            job_id: The ID of the job.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/matchingworkflows/{workflowName}/jobs/{jobId}"),
            path_params=[param[str]("workflowName", workflow_name), param[str]("jobId", job_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetMatchingJobOutput],
            error_mapper=get_matching_job2_error_mapper,
            request_options=request_options,
        )

    async def get_matching_workflow(
        self, workflow_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetMatchingWorkflowOutput, GetMatchingWorkflowErrorBody]:
        """Returns the MatchingWorkflow with a given name, if it exists.

        Args:
            workflow_name: The name of the workflow.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/matchingworkflows/{workflowName}"),
            path_params=[param[str]("workflowName", workflow_name)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetMatchingWorkflowOutput],
            error_mapper=get_matching_workflow_error_mapper,
            request_options=request_options,
        )

    async def list_matching_jobs2(
        self,
        workflow_name: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListMatchingJobsOutput, ListMatchingJobs2ErrorBody]:
        """Lists all jobs for a given workflow.

        Args:
            workflow_name: The name of the workflow to be retrieved.
            next_token: The pagination token from the previous API call.
            max_results: The maximum number of objects returned per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/matchingworkflows/{workflowName}/jobs"),
            path_params=[param[str]("workflowName", workflow_name)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListMatchingJobsOutput],
            error_mapper=list_matching_jobs2_error_mapper,
            request_options=request_options,
        )

    async def list_matching_workflows(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListMatchingWorkflowsOutput, ListMatchingWorkflowsErrorBody]:
        """Returns a list of all the MatchingWorkflows that have been created for an Amazon Web Services account.

        Args:
            next_token: The pagination token from the previous API call.
            max_results: The maximum number of objects returned per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/matchingworkflows"),
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListMatchingWorkflowsOutput],
            error_mapper=list_matching_workflows_error_mapper,
            request_options=request_options,
        )

    async def start_matching_job2(
        self, workflow_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[StartMatchingJobOutput, StartMatchingJob2ErrorBody]:
        """Starts the MatchingJob of a workflow. The workflow must have previously been created using the
        CreateMatchingWorkflow endpoint.

        Args:
            workflow_name: The name of the matching job to be retrieved.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/matchingworkflows/{workflowName}/jobs"),
            path_params=[param[str]("workflowName", workflow_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StartMatchingJobOutput],
            error_mapper=start_matching_job2_error_mapper,
            request_options=request_options,
        )

    async def update_matching_workflow(
        self,
        workflow_name: str,
        *,
        body: (
            MatchingworkflowsRequestUpdateMatchingWorkflow | MatchingworkflowsRequestUpdateMatchingWorkflowDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateMatchingWorkflowOutput, UpdateMatchingWorkflowErrorBody]:
        """Updates an existing matching workflow. The workflow must already exist for this operation to succeed. For
        workflows where resolutionType is PROVIDER, incremental processing is not supported.

        Args:
            workflow_name: The name of the workflow to be retrieved.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/matchingworkflows/{workflowName}"),
            path_params=[param[str]("workflowName", workflow_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    MatchingworkflowsRequestUpdateMatchingWorkflow
                    | MatchingworkflowsRequestUpdateMatchingWorkflowDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateMatchingWorkflowOutput],
            error_mapper=update_matching_workflow_error_mapper,
            request_options=request_options,
        )
