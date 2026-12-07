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
    async_empty_response,
    empty_response,
    param,
    unwrap,
)
from ..errors.delete_namespace_error import DeleteNamespaceErrorBody, delete_namespace_error_mapper
from ..errors.get_namespace_error import GetNamespaceErrorBody, get_namespace_error_mapper
from ..errors.list_namespaces_error import ListNamespacesErrorBody, list_namespaces_error_mapper
from ..models.enums.x_amz_target_aws_cloud_map_namespaces_api import XAmzTargetAwsCloudMapNamespacesApiOrStr
from ..models.enums.x_amz_target_get_namespace import XAmzTargetGetNamespaceOrStr
from ..models.enums.x_amz_target_list_namespaces import XAmzTargetListNamespacesOrStr
from ..server.server import Server


class Namespaces:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = NamespacesWithRawResponse(client, server, auth)

    def delete_namespace(
        self,
        x_amz_target: XAmzTargetAwsCloudMapNamespacesApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a namespace from the current account. If the namespace still contains one or more services, the
        request fails.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DuplicateRequest; ResourceInUse InvalidInput NamespaceNotFound ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_namespace(x_amz_target, request_options=request_options))

    def get_namespace(
        self, x_amz_target: XAmzTargetGetNamespaceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Gets information about a namespace.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidInput NamespaceNotFound ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_namespace(x_amz_target, request_options=request_options))

    def list_namespaces(
        self, x_amz_target: XAmzTargetListNamespacesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists summary information about the namespaces that were created by the current Amazon Web Services account
        and shared with the current Amazon Web Services account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidInput ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_namespaces(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> NamespacesWithRawResponse:
        return self._with_raw_response


class AsyncNamespaces:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncNamespacesWithRawResponse(client, server, auth)

    async def delete_namespace(
        self,
        x_amz_target: XAmzTargetAwsCloudMapNamespacesApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a namespace from the current account. If the namespace still contains one or more services, the
        request fails.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DuplicateRequest; ResourceInUse InvalidInput NamespaceNotFound ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_namespace(x_amz_target, request_options=request_options))

    async def get_namespace(
        self, x_amz_target: XAmzTargetGetNamespaceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Gets information about a namespace.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidInput NamespaceNotFound ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_namespace(x_amz_target, request_options=request_options))

    async def list_namespaces(
        self, x_amz_target: XAmzTargetListNamespacesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Lists summary information about the namespaces that were created by the current Amazon Web Services account
        and shared with the current Amazon Web Services account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidInput ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_namespaces(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncNamespacesWithRawResponse:
        return self._with_raw_response


class NamespacesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_namespace(
        self,
        x_amz_target: XAmzTargetAwsCloudMapNamespacesApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteNamespaceErrorBody]:
        """Deletes a namespace from the current account. If the namespace still contains one or more services, the
        request fails.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteNamespace"),
            headers=[
                param[XAmzTargetAwsCloudMapNamespacesApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_namespace_error_mapper,
            request_options=request_options,
        )

    def get_namespace(
        self, x_amz_target: XAmzTargetGetNamespaceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetNamespaceErrorBody]:
        """Gets information about a namespace.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetNamespace"),
            headers=[
                param[XAmzTargetGetNamespaceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_namespace_error_mapper,
            request_options=request_options,
        )

    def list_namespaces(
        self, x_amz_target: XAmzTargetListNamespacesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListNamespacesErrorBody]:
        """Lists summary information about the namespaces that were created by the current Amazon Web Services account
        and shared with the current Amazon Web Services account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListNamespaces"),
            headers=[
                param[XAmzTargetListNamespacesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_namespaces_error_mapper,
            request_options=request_options,
        )


class AsyncNamespacesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_namespace(
        self,
        x_amz_target: XAmzTargetAwsCloudMapNamespacesApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteNamespaceErrorBody]:
        """Deletes a namespace from the current account. If the namespace still contains one or more services, the
        request fails.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteNamespace"),
            headers=[
                param[XAmzTargetAwsCloudMapNamespacesApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_namespace_error_mapper,
            request_options=request_options,
        )

    async def get_namespace(
        self, x_amz_target: XAmzTargetGetNamespaceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetNamespaceErrorBody]:
        """Gets information about a namespace.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetNamespace"),
            headers=[
                param[XAmzTargetGetNamespaceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_namespace_error_mapper,
            request_options=request_options,
        )

    async def list_namespaces(
        self, x_amz_target: XAmzTargetListNamespacesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListNamespacesErrorBody]:
        """Lists summary information about the namespaces that were created by the current Amazon Web Services account
        and shared with the current Amazon Web Services account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListNamespaces"),
            headers=[
                param[XAmzTargetListNamespacesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_namespaces_error_mapper,
            request_options=request_options,
        )
