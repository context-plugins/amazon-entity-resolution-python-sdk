from __future__ import annotations

from typing import Any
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
from ..errors.list_tags_for_resource_error import ListTagsForResourceErrorBody, list_tags_for_resource_error_mapper
from ..errors.tag_resource_error import TagResourceErrorBody, tag_resource_error_mapper
from ..errors.untag_resource_error import UntagResourceErrorBody, untag_resource_error_mapper
from ..models.list_tags_for_resource_output import ListTagsForResourceOutput, ListTagsForResourceOutputDict
from ..server.server import Server


class Tags:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = TagsWithRawResponse(client, server, auth)

    def list_tags_for_resource(
        self, resource_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ListTagsForResourceOutput:
        """Displays the tags associated with an Entity Resolution resource. In Entity Resolution, SchemaMapping, and
        MatchingWorkflow can be tagged.

        Args:
            resource_arn: The ARN of the resource for which you want to view tags.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``ValidationException | ResourceNotFoundException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.list_tags_for_resource(resource_arn, request_options=request_options))

    def tag_resource(
        self,
        resource_arn: str,
        *,
        body: ListTagsForResourceOutput | ListTagsForResourceOutputDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Assigns one or more tags (key-value pairs) to the specified Entity Resolution resource. Tags can help you
        organize and categorize your resources. You can also use them to scope user permissions by granting a user
        permission to access or change only resources with certain tag values. In Entity Resolution, SchemaMapping and
        MatchingWorkflow can be tagged. Tags don't have any semantic meaning to Amazon Web Services and are interpreted
        strictly as strings of characters. You can use the TagResource action with a resource that already has tags. If
        you specify a new tag key, this tag is appended to the list of tags associated with the resource. If you specify
        a tag key that is already associated with the resource, the new tag value that you specify replaces the previous
        value for that tag.

        Args:
            resource_arn: The ARN of the resource for which you want to view tags.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``ValidationException | ResourceNotFoundException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.tag_resource(resource_arn, body=body, request_options=request_options))

    def untag_resource(
        self, resource_arn: str, tag_keys: list[str], *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Removes one or more tags from the specified Entity Resolution resource. In Entity Resolution, SchemaMapping,
        and MatchingWorkflow can be tagged.

        Args:
            resource_arn: The ARN of the resource for which you want to untag.
            tag_keys: The list of tag keys to remove from the resource.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ``error`` is ``ResourceNotFoundException |
                InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.untag_resource(resource_arn, tag_keys, request_options=request_options))

    @property
    def with_raw_response(self) -> TagsWithRawResponse:
        return self._with_raw_response


class AsyncTags:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncTagsWithRawResponse(client, server, auth)

    async def list_tags_for_resource(
        self, resource_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ListTagsForResourceOutput:
        """Displays the tags associated with an Entity Resolution resource. In Entity Resolution, SchemaMapping, and
        MatchingWorkflow can be tagged.

        Args:
            resource_arn: The ARN of the resource for which you want to view tags.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``ValidationException | ResourceNotFoundException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_tags_for_resource(resource_arn, request_options=request_options)
        )

    async def tag_resource(
        self,
        resource_arn: str,
        *,
        body: ListTagsForResourceOutput | ListTagsForResourceOutputDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Assigns one or more tags (key-value pairs) to the specified Entity Resolution resource. Tags can help you
        organize and categorize your resources. You can also use them to scope user permissions by granting a user
        permission to access or change only resources with certain tag values. In Entity Resolution, SchemaMapping and
        MatchingWorkflow can be tagged. Tags don't have any semantic meaning to Amazon Web Services and are interpreted
        strictly as strings of characters. You can use the TagResource action with a resource that already has tags. If
        you specify a new tag key, this tag is appended to the list of tags associated with the resource. If you specify
        a tag key that is already associated with the resource, the new tag value that you specify replaces the previous
        value for that tag.

        Args:
            resource_arn: The ARN of the resource for which you want to view tags.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``ValidationException | ResourceNotFoundException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.tag_resource(resource_arn, body=body, request_options=request_options)
        )

    async def untag_resource(
        self, resource_arn: str, tag_keys: list[str], *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Removes one or more tags from the specified Entity Resolution resource. In Entity Resolution, SchemaMapping,
        and MatchingWorkflow can be tagged.

        Args:
            resource_arn: The ARN of the resource for which you want to untag.
            tag_keys: The list of tag keys to remove from the resource.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ``error`` is ``ResourceNotFoundException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.untag_resource(resource_arn, tag_keys, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncTagsWithRawResponse:
        return self._with_raw_response


class TagsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def list_tags_for_resource(
        self, resource_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ListTagsForResourceOutput, ListTagsForResourceErrorBody]:
        """Displays the tags associated with an Entity Resolution resource. In Entity Resolution, SchemaMapping, and
        MatchingWorkflow can be tagged.

        Args:
            resource_arn: The ARN of the resource for which you want to view tags.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/tags/{resourceArn}"),
            path_params=[param[str]("resourceArn", resource_arn)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListTagsForResourceOutput],
            error_mapper=list_tags_for_resource_error_mapper,
            request_options=request_options,
        )

    def tag_resource(
        self,
        resource_arn: str,
        *,
        body: ListTagsForResourceOutput | ListTagsForResourceOutputDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], TagResourceErrorBody]:
        """Assigns one or more tags (key-value pairs) to the specified Entity Resolution resource. Tags can help you
        organize and categorize your resources. You can also use them to scope user permissions by granting a user
        permission to access or change only resources with certain tag values. In Entity Resolution, SchemaMapping and
        MatchingWorkflow can be tagged. Tags don't have any semantic meaning to Amazon Web Services and are interpreted
        strictly as strings of characters. You can use the TagResource action with a resource that already has tags. If
        you specify a new tag key, this tag is appended to the list of tags associated with the resource. If you specify
        a tag key that is already associated with the resource, the new tag value that you specify replaces the previous
        value for that tag.

        Args:
            resource_arn: The ARN of the resource for which you want to view tags.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/tags/{resourceArn}"),
            path_params=[param[str]("resourceArn", resource_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListTagsForResourceOutput | ListTagsForResourceOutputDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=tag_resource_error_mapper,
            request_options=request_options,
        )

    def untag_resource(
        self, resource_arn: str, tag_keys: list[str], *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], UntagResourceErrorBody]:
        """Removes one or more tags from the specified Entity Resolution resource. In Entity Resolution, SchemaMapping,
        and MatchingWorkflow can be tagged.

        Args:
            resource_arn: The ARN of the resource for which you want to untag.
            tag_keys: The list of tag keys to remove from the resource.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/tags/{resourceArn}"),
            path_params=[param[str]("resourceArn", resource_arn)],
            query_params=[param[list[str]]("tagKeys", tag_keys)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=untag_resource_error_mapper,
            request_options=request_options,
        )


class AsyncTagsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def list_tags_for_resource(
        self, resource_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ListTagsForResourceOutput, ListTagsForResourceErrorBody]:
        """Displays the tags associated with an Entity Resolution resource. In Entity Resolution, SchemaMapping, and
        MatchingWorkflow can be tagged.

        Args:
            resource_arn: The ARN of the resource for which you want to view tags.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/tags/{resourceArn}"),
            path_params=[param[str]("resourceArn", resource_arn)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListTagsForResourceOutput],
            error_mapper=list_tags_for_resource_error_mapper,
            request_options=request_options,
        )

    async def tag_resource(
        self,
        resource_arn: str,
        *,
        body: ListTagsForResourceOutput | ListTagsForResourceOutputDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], TagResourceErrorBody]:
        """Assigns one or more tags (key-value pairs) to the specified Entity Resolution resource. Tags can help you
        organize and categorize your resources. You can also use them to scope user permissions by granting a user
        permission to access or change only resources with certain tag values. In Entity Resolution, SchemaMapping and
        MatchingWorkflow can be tagged. Tags don't have any semantic meaning to Amazon Web Services and are interpreted
        strictly as strings of characters. You can use the TagResource action with a resource that already has tags. If
        you specify a new tag key, this tag is appended to the list of tags associated with the resource. If you specify
        a tag key that is already associated with the resource, the new tag value that you specify replaces the previous
        value for that tag.

        Args:
            resource_arn: The ARN of the resource for which you want to view tags.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/tags/{resourceArn}"),
            path_params=[param[str]("resourceArn", resource_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListTagsForResourceOutput | ListTagsForResourceOutputDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=tag_resource_error_mapper,
            request_options=request_options,
        )

    async def untag_resource(
        self, resource_arn: str, tag_keys: list[str], *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], UntagResourceErrorBody]:
        """Removes one or more tags from the specified Entity Resolution resource. In Entity Resolution, SchemaMapping,
        and MatchingWorkflow can be tagged.

        Args:
            resource_arn: The ARN of the resource for which you want to untag.
            tag_keys: The list of tag keys to remove from the resource.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/tags/{resourceArn}"),
            path_params=[param[str]("resourceArn", resource_arn)],
            query_params=[param[list[str]]("tagKeys", tag_keys)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=untag_resource_error_mapper,
            request_options=request_options,
        )
