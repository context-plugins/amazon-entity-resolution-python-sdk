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
from ..errors.get_id_mapping_job_error import GetIdMappingJobErrorBody, get_id_mapping_job_error_mapper
from ..errors.get_matching_job_error import GetMatchingJobErrorBody, get_matching_job_error_mapper
from ..errors.list_id_mapping_jobs_error import ListIdMappingJobsErrorBody, list_id_mapping_jobs_error_mapper
from ..errors.list_matching_jobs_error import ListMatchingJobsErrorBody, list_matching_jobs_error_mapper
from ..errors.start_id_mapping_job_error import StartIdMappingJobErrorBody, start_id_mapping_job_error_mapper
from ..errors.start_matching_job_error import StartMatchingJobErrorBody, start_matching_job_error_mapper
from ..models.get_id_mapping_job_output import GetIdMappingJobOutput
from ..models.get_matching_job_output import GetMatchingJobOutput
from ..models.idmappingworkflows_jobs_request import IdmappingworkflowsJobsRequest, IdmappingworkflowsJobsRequestDict
from ..models.list_id_mapping_jobs_output import ListIdMappingJobsOutput
from ..models.list_matching_jobs_output import ListMatchingJobsOutput
from ..models.start_id_mapping_job_output import StartIdMappingJobOutput
from ..models.start_matching_job_output import StartMatchingJobOutput
from ..server.server import Server


class Jobs:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = JobsWithRawResponse(client, server, auth)

    def get_id_mapping_job(
        self, workflow_name: str, job_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetIdMappingJobOutput:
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
            self._with_raw_response.get_id_mapping_job(workflow_name, job_id, request_options=request_options)
        )

    def get_matching_job(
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
        return unwrap(self._with_raw_response.get_matching_job(workflow_name, job_id, request_options=request_options))

    def list_id_mapping_jobs(
        self,
        workflow_name: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListIdMappingJobsOutput:
        """Lists all ID mapping jobs for a given workflow.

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
            self._with_raw_response.list_id_mapping_jobs(
                workflow_name, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    def list_matching_jobs(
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
            self._with_raw_response.list_matching_jobs(
                workflow_name, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    def start_id_mapping_job(
        self,
        workflow_name: str,
        *,
        body: IdmappingworkflowsJobsRequest | IdmappingworkflowsJobsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> StartIdMappingJobOutput:
        """Starts the IdMappingJob of a workflow. The workflow must have previously been created using the
        CreateIdMappingWorkflow endpoint.

        Args:
            workflow_name: The name of the ID mapping job to be retrieved.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; ValidationException ExceedsLimitException
                InternalServerException ResourceNotFoundException ThrottlingException ``error`` is ``ConflictException |
                ExceedsLimitException | AccessDeniedException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.start_id_mapping_job(workflow_name, body=body, request_options=request_options)
        )

    def start_matching_job(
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
        return unwrap(self._with_raw_response.start_matching_job(workflow_name, request_options=request_options))

    @property
    def with_raw_response(self) -> JobsWithRawResponse:
        return self._with_raw_response


class AsyncJobs:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncJobsWithRawResponse(client, server, auth)

    async def get_id_mapping_job(
        self, workflow_name: str, job_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetIdMappingJobOutput:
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
            await self._with_raw_response.get_id_mapping_job(workflow_name, job_id, request_options=request_options)
        )

    async def get_matching_job(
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
            await self._with_raw_response.get_matching_job(workflow_name, job_id, request_options=request_options)
        )

    async def list_id_mapping_jobs(
        self,
        workflow_name: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListIdMappingJobsOutput:
        """Lists all ID mapping jobs for a given workflow.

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
            await self._with_raw_response.list_id_mapping_jobs(
                workflow_name, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    async def list_matching_jobs(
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
            await self._with_raw_response.list_matching_jobs(
                workflow_name, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    async def start_id_mapping_job(
        self,
        workflow_name: str,
        *,
        body: IdmappingworkflowsJobsRequest | IdmappingworkflowsJobsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StartIdMappingJobOutput:
        """Starts the IdMappingJob of a workflow. The workflow must have previously been created using the
        CreateIdMappingWorkflow endpoint.

        Args:
            workflow_name: The name of the ID mapping job to be retrieved.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; ValidationException ExceedsLimitException
                InternalServerException ResourceNotFoundException ThrottlingException ``error`` is ``ConflictException |
                ExceedsLimitException | AccessDeniedException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.start_id_mapping_job(
                workflow_name, body=body, request_options=request_options
            ),
        )

    async def start_matching_job(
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
        return unwrap(await self._with_raw_response.start_matching_job(workflow_name, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncJobsWithRawResponse:
        return self._with_raw_response


class JobsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_id_mapping_job(
        self, workflow_name: str, job_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetIdMappingJobOutput, GetIdMappingJobErrorBody]:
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
            url_template=self._server.default("/idmappingworkflows/{workflowName}/jobs/{jobId}"),
            path_params=[param[str]("workflowName", workflow_name), param[str]("jobId", job_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetIdMappingJobOutput],
            error_mapper=get_id_mapping_job_error_mapper,
            request_options=request_options,
        )

    def get_matching_job(
        self, workflow_name: str, job_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetMatchingJobOutput, GetMatchingJobErrorBody]:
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
            error_mapper=get_matching_job_error_mapper,
            request_options=request_options,
        )

    def list_id_mapping_jobs(
        self,
        workflow_name: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListIdMappingJobsOutput, ListIdMappingJobsErrorBody]:
        """Lists all ID mapping jobs for a given workflow.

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
            url_template=self._server.default("/idmappingworkflows/{workflowName}/jobs"),
            path_params=[param[str]("workflowName", workflow_name)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListIdMappingJobsOutput],
            error_mapper=list_id_mapping_jobs_error_mapper,
            request_options=request_options,
        )

    def list_matching_jobs(
        self,
        workflow_name: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListMatchingJobsOutput, ListMatchingJobsErrorBody]:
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
            error_mapper=list_matching_jobs_error_mapper,
            request_options=request_options,
        )

    def start_id_mapping_job(
        self,
        workflow_name: str,
        *,
        body: IdmappingworkflowsJobsRequest | IdmappingworkflowsJobsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[StartIdMappingJobOutput, StartIdMappingJobErrorBody]:
        """Starts the IdMappingJob of a workflow. The workflow must have previously been created using the
        CreateIdMappingWorkflow endpoint.

        Args:
            workflow_name: The name of the ID mapping job to be retrieved.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/idmappingworkflows/{workflowName}/jobs"),
            path_params=[param[str]("workflowName", workflow_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[IdmappingworkflowsJobsRequest | IdmappingworkflowsJobsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StartIdMappingJobOutput],
            error_mapper=start_id_mapping_job_error_mapper,
            request_options=request_options,
        )

    def start_matching_job(
        self, workflow_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[StartMatchingJobOutput, StartMatchingJobErrorBody]:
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
            error_mapper=start_matching_job_error_mapper,
            request_options=request_options,
        )


class AsyncJobsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_id_mapping_job(
        self, workflow_name: str, job_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetIdMappingJobOutput, GetIdMappingJobErrorBody]:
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
            url_template=self._server.default("/idmappingworkflows/{workflowName}/jobs/{jobId}"),
            path_params=[param[str]("workflowName", workflow_name), param[str]("jobId", job_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetIdMappingJobOutput],
            error_mapper=get_id_mapping_job_error_mapper,
            request_options=request_options,
        )

    async def get_matching_job(
        self, workflow_name: str, job_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetMatchingJobOutput, GetMatchingJobErrorBody]:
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
            error_mapper=get_matching_job_error_mapper,
            request_options=request_options,
        )

    async def list_id_mapping_jobs(
        self,
        workflow_name: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListIdMappingJobsOutput, ListIdMappingJobsErrorBody]:
        """Lists all ID mapping jobs for a given workflow.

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
            url_template=self._server.default("/idmappingworkflows/{workflowName}/jobs"),
            path_params=[param[str]("workflowName", workflow_name)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListIdMappingJobsOutput],
            error_mapper=list_id_mapping_jobs_error_mapper,
            request_options=request_options,
        )

    async def list_matching_jobs(
        self,
        workflow_name: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListMatchingJobsOutput, ListMatchingJobsErrorBody]:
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
            error_mapper=list_matching_jobs_error_mapper,
            request_options=request_options,
        )

    async def start_id_mapping_job(
        self,
        workflow_name: str,
        *,
        body: IdmappingworkflowsJobsRequest | IdmappingworkflowsJobsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StartIdMappingJobOutput, StartIdMappingJobErrorBody]:
        """Starts the IdMappingJob of a workflow. The workflow must have previously been created using the
        CreateIdMappingWorkflow endpoint.

        Args:
            workflow_name: The name of the ID mapping job to be retrieved.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/idmappingworkflows/{workflowName}/jobs"),
            path_params=[param[str]("workflowName", workflow_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[IdmappingworkflowsJobsRequest | IdmappingworkflowsJobsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StartIdMappingJobOutput],
            error_mapper=start_id_mapping_job_error_mapper,
            request_options=request_options,
        )

    async def start_matching_job(
        self, workflow_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[StartMatchingJobOutput, StartMatchingJobErrorBody]:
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
            error_mapper=start_matching_job_error_mapper,
            request_options=request_options,
        )
