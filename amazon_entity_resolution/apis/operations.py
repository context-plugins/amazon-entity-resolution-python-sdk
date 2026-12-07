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
from ..errors.batch_delete_unique_id_error import BatchDeleteUniqueIdErrorBody, batch_delete_unique_id_error_mapper
from ..errors.generate_match_id_error import GenerateMatchIdErrorBody, generate_match_id_error_mapper
from ..errors.get_provider_service_error import GetProviderServiceErrorBody, get_provider_service_error_mapper
from ..errors.list_provider_services_error import ListProviderServicesErrorBody, list_provider_services_error_mapper
from ..models.batch_delete_unique_id_output import BatchDeleteUniqueIdOutput
from ..models.generate_match_id_output import GenerateMatchIdOutput
from ..models.get_provider_service_output import GetProviderServiceOutput
from ..models.list_provider_services_output import ListProviderServicesOutput
from ..models.matchingworkflows_generate_matches_request import (
    MatchingworkflowsGenerateMatchesRequest,
    MatchingworkflowsGenerateMatchesRequestDict,
)
from ..server.server import Server


class Operations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = OperationsWithRawResponse(client, server, auth)

    def batch_delete_unique_id(
        self,
        workflow_name: str,
        unique_ids: list[str],
        *,
        input_source: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> BatchDeleteUniqueIdOutput:
        """Deletes multiple unique IDs in a matching workflow.

        Args:
            workflow_name: The name of the workflow.
            unique_ids: The unique IDs to delete.
            input_source: The input source for the batch delete unique ID operation.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``ValidationException | ResourceNotFoundException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.batch_delete_unique_id(
                workflow_name, unique_ids, input_source=input_source, request_options=request_options
            ),
        )

    def generate_match_id(
        self,
        workflow_name: str,
        *,
        body: MatchingworkflowsGenerateMatchesRequest | MatchingworkflowsGenerateMatchesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GenerateMatchIdOutput:
        """Generates or retrieves Match IDs for records using a rule-based matching workflow. When you call this
        operation, it processes your records against the workflow's matching rules to identify potential matches. For
        existing records, it retrieves their Match IDs and associated rules. For records without matches, it generates
        new Match IDs. The operation saves results to Amazon S3. The processing type (processingType) you choose affects
        both the accuracy and response time of the operation. Additional charges apply for each API call, whether made
        through the Entity Resolution console or directly via the API. The rule-based matching workflow must exist and
        be active before calling this operation.

        Args:
            workflow_name: The name of the rule-based matching workflow.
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
            self._with_raw_response.generate_match_id(workflow_name, body=body, request_options=request_options)
        )

    def get_provider_service(
        self, provider_name: str, provider_service_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetProviderServiceOutput:
        """Returns the ProviderService of a given name.

        Args:
            provider_name: The name of the provider. This name is typically the company name.
            provider_service_name: The ARN (Amazon Resource Name) of the product that the provider service provides.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_provider_service(
                provider_name, provider_service_name, request_options=request_options
            ),
        )

    def list_provider_services(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        provider_name: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListProviderServicesOutput:
        """Returns a list of all the ProviderServices that are available in this Amazon Web Services Region.

        Args:
            next_token: The pagination token from the previous API call.
            max_results: The maximum number of objects returned per page.
            provider_name: The name of the provider. This name is typically the company name.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.list_provider_services(
                next_token=next_token,
                max_results=max_results,
                provider_name=provider_name,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> OperationsWithRawResponse:
        return self._with_raw_response


class AsyncOperations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncOperationsWithRawResponse(client, server, auth)

    async def batch_delete_unique_id(
        self,
        workflow_name: str,
        unique_ids: list[str],
        *,
        input_source: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> BatchDeleteUniqueIdOutput:
        """Deletes multiple unique IDs in a matching workflow.

        Args:
            workflow_name: The name of the workflow.
            unique_ids: The unique IDs to delete.
            input_source: The input source for the batch delete unique ID operation.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``ValidationException | ResourceNotFoundException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.batch_delete_unique_id(
                workflow_name, unique_ids, input_source=input_source, request_options=request_options
            ),
        )

    async def generate_match_id(
        self,
        workflow_name: str,
        *,
        body: MatchingworkflowsGenerateMatchesRequest | MatchingworkflowsGenerateMatchesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GenerateMatchIdOutput:
        """Generates or retrieves Match IDs for records using a rule-based matching workflow. When you call this
        operation, it processes your records against the workflow's matching rules to identify potential matches. For
        existing records, it retrieves their Match IDs and associated rules. For records without matches, it generates
        new Match IDs. The operation saves results to Amazon S3. The processing type (processingType) you choose affects
        both the accuracy and response time of the operation. Additional charges apply for each API call, whether made
        through the Entity Resolution console or directly via the API. The rule-based matching workflow must exist and
        be active before calling this operation.

        Args:
            workflow_name: The name of the rule-based matching workflow.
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
            await self._with_raw_response.generate_match_id(workflow_name, body=body, request_options=request_options)
        )

    async def get_provider_service(
        self,
        provider_name: str,
        provider_service_name: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetProviderServiceOutput:
        """Returns the ProviderService of a given name.

        Args:
            provider_name: The name of the provider. This name is typically the company name.
            provider_service_name: The ARN (Amazon Resource Name) of the product that the provider service provides.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_provider_service(
                provider_name, provider_service_name, request_options=request_options
            ),
        )

    async def list_provider_services(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        provider_name: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListProviderServicesOutput:
        """Returns a list of all the ProviderServices that are available in this Amazon Web Services Region.

        Args:
            next_token: The pagination token from the previous API call.
            max_results: The maximum number of objects returned per page.
            provider_name: The name of the provider. This name is typically the company name.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.list_provider_services(
                next_token=next_token,
                max_results=max_results,
                provider_name=provider_name,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncOperationsWithRawResponse:
        return self._with_raw_response


class OperationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def batch_delete_unique_id(
        self,
        workflow_name: str,
        unique_ids: list[str],
        *,
        input_source: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchDeleteUniqueIdOutput, BatchDeleteUniqueIdErrorBody]:
        """Deletes multiple unique IDs in a matching workflow.

        Args:
            workflow_name: The name of the workflow.
            unique_ids: The unique IDs to delete.
            input_source: The input source for the batch delete unique ID operation.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/matchingworkflows/{workflowName}/uniqueids"),
            path_params=[param[str]("workflowName", workflow_name)],
            headers=[
                param[list[str]]("uniqueIds", unique_ids),
                param[str | None]("inputSource", input_source),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[BatchDeleteUniqueIdOutput],
            error_mapper=batch_delete_unique_id_error_mapper,
            request_options=request_options,
        )

    def generate_match_id(
        self,
        workflow_name: str,
        *,
        body: MatchingworkflowsGenerateMatchesRequest | MatchingworkflowsGenerateMatchesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GenerateMatchIdOutput, GenerateMatchIdErrorBody]:
        """Generates or retrieves Match IDs for records using a rule-based matching workflow. When you call this
        operation, it processes your records against the workflow's matching rules to identify potential matches. For
        existing records, it retrieves their Match IDs and associated rules. For records without matches, it generates
        new Match IDs. The operation saves results to Amazon S3. The processing type (processingType) you choose affects
        both the accuracy and response time of the operation. Additional charges apply for each API call, whether made
        through the Entity Resolution console or directly via the API. The rule-based matching workflow must exist and
        be active before calling this operation.

        Args:
            workflow_name: The name of the rule-based matching workflow.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/matchingworkflows/{workflowName}/generateMatches"),
            path_params=[param[str]("workflowName", workflow_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                MatchingworkflowsGenerateMatchesRequest | MatchingworkflowsGenerateMatchesRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GenerateMatchIdOutput],
            error_mapper=generate_match_id_error_mapper,
            request_options=request_options,
        )

    def get_provider_service(
        self, provider_name: str, provider_service_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetProviderServiceOutput, GetProviderServiceErrorBody]:
        """Returns the ProviderService of a given name.

        Args:
            provider_name: The name of the provider. This name is typically the company name.
            provider_service_name: The ARN (Amazon Resource Name) of the product that the provider service provides.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/providerservices/{providerName}/{providerServiceName}"),
            path_params=[
                param[str]("providerName", provider_name),
                param[str]("providerServiceName", provider_service_name),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetProviderServiceOutput],
            error_mapper=get_provider_service_error_mapper,
            request_options=request_options,
        )

    def list_provider_services(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        provider_name: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListProviderServicesOutput, ListProviderServicesErrorBody]:
        """Returns a list of all the ProviderServices that are available in this Amazon Web Services Region.

        Args:
            next_token: The pagination token from the previous API call.
            max_results: The maximum number of objects returned per page.
            provider_name: The name of the provider. This name is typically the company name.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/providerservices"),
            query_params=[
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
                param[str | None]("providerName", provider_name),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListProviderServicesOutput],
            error_mapper=list_provider_services_error_mapper,
            request_options=request_options,
        )


class AsyncOperationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def batch_delete_unique_id(
        self,
        workflow_name: str,
        unique_ids: list[str],
        *,
        input_source: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchDeleteUniqueIdOutput, BatchDeleteUniqueIdErrorBody]:
        """Deletes multiple unique IDs in a matching workflow.

        Args:
            workflow_name: The name of the workflow.
            unique_ids: The unique IDs to delete.
            input_source: The input source for the batch delete unique ID operation.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/matchingworkflows/{workflowName}/uniqueids"),
            path_params=[param[str]("workflowName", workflow_name)],
            headers=[
                param[list[str]]("uniqueIds", unique_ids),
                param[str | None]("inputSource", input_source),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[BatchDeleteUniqueIdOutput],
            error_mapper=batch_delete_unique_id_error_mapper,
            request_options=request_options,
        )

    async def generate_match_id(
        self,
        workflow_name: str,
        *,
        body: MatchingworkflowsGenerateMatchesRequest | MatchingworkflowsGenerateMatchesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GenerateMatchIdOutput, GenerateMatchIdErrorBody]:
        """Generates or retrieves Match IDs for records using a rule-based matching workflow. When you call this
        operation, it processes your records against the workflow's matching rules to identify potential matches. For
        existing records, it retrieves their Match IDs and associated rules. For records without matches, it generates
        new Match IDs. The operation saves results to Amazon S3. The processing type (processingType) you choose affects
        both the accuracy and response time of the operation. Additional charges apply for each API call, whether made
        through the Entity Resolution console or directly via the API. The rule-based matching workflow must exist and
        be active before calling this operation.

        Args:
            workflow_name: The name of the rule-based matching workflow.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/matchingworkflows/{workflowName}/generateMatches"),
            path_params=[param[str]("workflowName", workflow_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                MatchingworkflowsGenerateMatchesRequest | MatchingworkflowsGenerateMatchesRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GenerateMatchIdOutput],
            error_mapper=generate_match_id_error_mapper,
            request_options=request_options,
        )

    async def get_provider_service(
        self,
        provider_name: str,
        provider_service_name: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetProviderServiceOutput, GetProviderServiceErrorBody]:
        """Returns the ProviderService of a given name.

        Args:
            provider_name: The name of the provider. This name is typically the company name.
            provider_service_name: The ARN (Amazon Resource Name) of the product that the provider service provides.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/providerservices/{providerName}/{providerServiceName}"),
            path_params=[
                param[str]("providerName", provider_name),
                param[str]("providerServiceName", provider_service_name),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetProviderServiceOutput],
            error_mapper=get_provider_service_error_mapper,
            request_options=request_options,
        )

    async def list_provider_services(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        provider_name: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListProviderServicesOutput, ListProviderServicesErrorBody]:
        """Returns a list of all the ProviderServices that are available in this Amazon Web Services Region.

        Args:
            next_token: The pagination token from the previous API call.
            max_results: The maximum number of objects returned per page.
            provider_name: The name of the provider. This name is typically the company name.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/providerservices"),
            query_params=[
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
                param[str | None]("providerName", provider_name),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListProviderServicesOutput],
            error_mapper=list_provider_services_error_mapper,
            request_options=request_options,
        )
