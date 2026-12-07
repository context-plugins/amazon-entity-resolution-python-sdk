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
from ..errors.add_policy_statement_error import AddPolicyStatementErrorBody, add_policy_statement_error_mapper
from ..errors.delete_policy_statement_error import DeletePolicyStatementErrorBody, delete_policy_statement_error_mapper
from ..errors.get_policy_error import GetPolicyErrorBody, get_policy_error_mapper
from ..errors.put_policy_error import PutPolicyErrorBody, put_policy_error_mapper
from ..models.add_policy_statement_output import AddPolicyStatementOutput
from ..models.delete_policy_statement_output import DeletePolicyStatementOutput
from ..models.get_policy_output import GetPolicyOutput
from ..models.policies_request import PoliciesRequest, PoliciesRequestDict
from ..models.policies_request_put_policy import PoliciesRequestPutPolicy, PoliciesRequestPutPolicyDict
from ..models.put_policy_output import PutPolicyOutput
from ..server.server import Server


class Policies:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = PoliciesWithRawResponse(client, server, auth)

    def add_policy_statement(
        self,
        arn: str,
        statement_id: str,
        *,
        body: PoliciesRequest | PoliciesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AddPolicyStatementOutput:
        """Adds a policy statement object. To retrieve a list of existing policy statements, use the GetPolicy API.

        Args:
            arn: The Amazon Resource Name (ARN) of the resource that will be accessed by the principal.
            statement_id: A statement identifier that differentiates the statement from others in the same policy.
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
            self._with_raw_response.add_policy_statement(arn, statement_id, body=body, request_options=request_options)
        )

    def delete_policy_statement(
        self, arn: str, statement_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DeletePolicyStatementOutput:
        """Deletes the policy statement.

        Args:
            arn: The ARN of the resource for which the policy need to be deleted.
            statement_id: A statement identifier that differentiates the statement from others in the same policy.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; ValidationException InternalServerException
                ResourceNotFoundException ThrottlingException ``error`` is ``ConflictException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_policy_statement(arn, statement_id, request_options=request_options)
        )

    def get_policy(self, arn: str, *, request_options: RequestOptionsOrDict | None = None) -> GetPolicyOutput:
        """Returns the resource-based policy.

        Args:
            arn: The Amazon Resource Name (ARN) of the resource for which the policy need to be returned.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_policy(arn, request_options=request_options))

    def put_policy(
        self,
        arn: str,
        *,
        body: PoliciesRequestPutPolicy | PoliciesRequestPutPolicyDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> PutPolicyOutput:
        """Updates the resource-based policy.

        Args:
            arn: The Amazon Resource Name (ARN) of the resource for which the policy needs to be updated.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; ValidationException InternalServerException
                ResourceNotFoundException ThrottlingException ``error`` is ``ConflictException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.put_policy(arn, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> PoliciesWithRawResponse:
        return self._with_raw_response


class AsyncPolicies:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncPoliciesWithRawResponse(client, server, auth)

    async def add_policy_statement(
        self,
        arn: str,
        statement_id: str,
        *,
        body: PoliciesRequest | PoliciesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AddPolicyStatementOutput:
        """Adds a policy statement object. To retrieve a list of existing policy statements, use the GetPolicy API.

        Args:
            arn: The Amazon Resource Name (ARN) of the resource that will be accessed by the principal.
            statement_id: A statement identifier that differentiates the statement from others in the same policy.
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
            await self._with_raw_response.add_policy_statement(
                arn, statement_id, body=body, request_options=request_options
            ),
        )

    async def delete_policy_statement(
        self, arn: str, statement_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DeletePolicyStatementOutput:
        """Deletes the policy statement.

        Args:
            arn: The ARN of the resource for which the policy need to be deleted.
            statement_id: A statement identifier that differentiates the statement from others in the same policy.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; ValidationException InternalServerException
                ResourceNotFoundException ThrottlingException ``error`` is ``ConflictException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_policy_statement(arn, statement_id, request_options=request_options)
        )

    async def get_policy(
        self, arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetPolicyOutput:
        """Returns the resource-based policy.

        Args:
            arn: The Amazon Resource Name (ARN) of the resource for which the policy need to be returned.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.get_policy(arn, request_options=request_options))

    async def put_policy(
        self,
        arn: str,
        *,
        body: PoliciesRequestPutPolicy | PoliciesRequestPutPolicyDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> PutPolicyOutput:
        """Updates the resource-based policy.

        Args:
            arn: The Amazon Resource Name (ARN) of the resource for which the policy needs to be updated.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; ValidationException InternalServerException
                ResourceNotFoundException ThrottlingException ``error`` is ``ConflictException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.put_policy(arn, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncPoliciesWithRawResponse:
        return self._with_raw_response


class PoliciesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def add_policy_statement(
        self,
        arn: str,
        statement_id: str,
        *,
        body: PoliciesRequest | PoliciesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AddPolicyStatementOutput, AddPolicyStatementErrorBody]:
        """Adds a policy statement object. To retrieve a list of existing policy statements, use the GetPolicy API.

        Args:
            arn: The Amazon Resource Name (ARN) of the resource that will be accessed by the principal.
            statement_id: A statement identifier that differentiates the statement from others in the same policy.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/policies/{arn}/{statementId}"),
            path_params=[param[str]("arn", arn), param[str]("statementId", statement_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PoliciesRequest | PoliciesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[AddPolicyStatementOutput],
            error_mapper=add_policy_statement_error_mapper,
            request_options=request_options,
        )

    def delete_policy_statement(
        self, arn: str, statement_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DeletePolicyStatementOutput, DeletePolicyStatementErrorBody]:
        """Deletes the policy statement.

        Args:
            arn: The ARN of the resource for which the policy need to be deleted.
            statement_id: A statement identifier that differentiates the statement from others in the same policy.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/policies/{arn}/{statementId}"),
            path_params=[param[str]("arn", arn), param[str]("statementId", statement_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeletePolicyStatementOutput],
            error_mapper=delete_policy_statement_error_mapper,
            request_options=request_options,
        )

    def get_policy(
        self, arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetPolicyOutput, GetPolicyErrorBody]:
        """Returns the resource-based policy.

        Args:
            arn: The Amazon Resource Name (ARN) of the resource for which the policy need to be returned.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/policies/{arn}"),
            path_params=[param[str]("arn", arn)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetPolicyOutput],
            error_mapper=get_policy_error_mapper,
            request_options=request_options,
        )

    def put_policy(
        self,
        arn: str,
        *,
        body: PoliciesRequestPutPolicy | PoliciesRequestPutPolicyDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[PutPolicyOutput, PutPolicyErrorBody]:
        """Updates the resource-based policy.

        Args:
            arn: The Amazon Resource Name (ARN) of the resource for which the policy needs to be updated.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/policies/{arn}"),
            path_params=[param[str]("arn", arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PoliciesRequestPutPolicy | PoliciesRequestPutPolicyDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[PutPolicyOutput],
            error_mapper=put_policy_error_mapper,
            request_options=request_options,
        )


class AsyncPoliciesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def add_policy_statement(
        self,
        arn: str,
        statement_id: str,
        *,
        body: PoliciesRequest | PoliciesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AddPolicyStatementOutput, AddPolicyStatementErrorBody]:
        """Adds a policy statement object. To retrieve a list of existing policy statements, use the GetPolicy API.

        Args:
            arn: The Amazon Resource Name (ARN) of the resource that will be accessed by the principal.
            statement_id: A statement identifier that differentiates the statement from others in the same policy.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/policies/{arn}/{statementId}"),
            path_params=[param[str]("arn", arn), param[str]("statementId", statement_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PoliciesRequest | PoliciesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[AddPolicyStatementOutput],
            error_mapper=add_policy_statement_error_mapper,
            request_options=request_options,
        )

    async def delete_policy_statement(
        self, arn: str, statement_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DeletePolicyStatementOutput, DeletePolicyStatementErrorBody]:
        """Deletes the policy statement.

        Args:
            arn: The ARN of the resource for which the policy need to be deleted.
            statement_id: A statement identifier that differentiates the statement from others in the same policy.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/policies/{arn}/{statementId}"),
            path_params=[param[str]("arn", arn), param[str]("statementId", statement_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeletePolicyStatementOutput],
            error_mapper=delete_policy_statement_error_mapper,
            request_options=request_options,
        )

    async def get_policy(
        self, arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetPolicyOutput, GetPolicyErrorBody]:
        """Returns the resource-based policy.

        Args:
            arn: The Amazon Resource Name (ARN) of the resource for which the policy need to be returned.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/policies/{arn}"),
            path_params=[param[str]("arn", arn)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetPolicyOutput],
            error_mapper=get_policy_error_mapper,
            request_options=request_options,
        )

    async def put_policy(
        self,
        arn: str,
        *,
        body: PoliciesRequestPutPolicy | PoliciesRequestPutPolicyDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[PutPolicyOutput, PutPolicyErrorBody]:
        """Updates the resource-based policy.

        Args:
            arn: The Amazon Resource Name (ARN) of the resource for which the policy needs to be updated.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/policies/{arn}"),
            path_params=[param[str]("arn", arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PoliciesRequestPutPolicy | PoliciesRequestPutPolicyDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[PutPolicyOutput],
            error_mapper=put_policy_error_mapper,
            request_options=request_options,
        )
