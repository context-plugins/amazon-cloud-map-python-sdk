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
from ..errors.delete_service_attributes_error import (
    DeleteServiceAttributesErrorBody,
    delete_service_attributes_error_mapper,
)
from ..errors.get_service_attributes_error import GetServiceAttributesErrorBody, get_service_attributes_error_mapper
from ..errors.update_service_attributes_error import (
    UpdateServiceAttributesErrorBody,
    update_service_attributes_error_mapper,
)
from ..models.enums.x_amz_target_aws_cloud_map_service_attribute_api import (
    XAmzTargetAwsCloudMapServiceAttributeApiOrStr,
)
from ..models.enums.x_amz_target_get_service_attributes import XAmzTargetGetServiceAttributesOrStr
from ..models.enums.x_amz_target_update_service_attributes import XAmzTargetUpdateServiceAttributesOrStr
from ..server.server import Server


class ServiceAttribute:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ServiceAttributeWithRawResponse(client, server, auth)

    def delete_service_attributes(
        self,
        x_amz_target: XAmzTargetAwsCloudMapServiceAttributeApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes specific attributes associated with a service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidInput ServiceNotFound ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_service_attributes(x_amz_target, request_options=request_options))

    def get_service_attributes(
        self, x_amz_target: XAmzTargetGetServiceAttributesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns the attributes associated with a specified service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidInput ServiceNotFound ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_service_attributes(x_amz_target, request_options=request_options))

    def update_service_attributes(
        self,
        x_amz_target: XAmzTargetUpdateServiceAttributesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Submits a request to update a specified service to add service-level attributes.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidInput; ServiceAttributesLimitExceededException ServiceNotFound ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.update_service_attributes(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> ServiceAttributeWithRawResponse:
        return self._with_raw_response


class AsyncServiceAttribute:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncServiceAttributeWithRawResponse(client, server, auth)

    async def delete_service_attributes(
        self,
        x_amz_target: XAmzTargetAwsCloudMapServiceAttributeApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes specific attributes associated with a service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidInput ServiceNotFound ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_service_attributes(x_amz_target, request_options=request_options)
        )

    async def get_service_attributes(
        self,
        x_amz_target: XAmzTargetGetServiceAttributesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the attributes associated with a specified service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidInput ServiceNotFound ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_service_attributes(x_amz_target, request_options=request_options)
        )

    async def update_service_attributes(
        self,
        x_amz_target: XAmzTargetUpdateServiceAttributesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Submits a request to update a specified service to add service-level attributes.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidInput; ServiceAttributesLimitExceededException ServiceNotFound ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.update_service_attributes(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncServiceAttributeWithRawResponse:
        return self._with_raw_response


class ServiceAttributeWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_service_attributes(
        self,
        x_amz_target: XAmzTargetAwsCloudMapServiceAttributeApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteServiceAttributesErrorBody]:
        """Deletes specific attributes associated with a service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteServiceAttributes"),
            headers=[
                param[XAmzTargetAwsCloudMapServiceAttributeApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_service_attributes_error_mapper,
            request_options=request_options,
        )

    def get_service_attributes(
        self, x_amz_target: XAmzTargetGetServiceAttributesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetServiceAttributesErrorBody]:
        """Returns the attributes associated with a specified service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetServiceAttributes"),
            headers=[
                param[XAmzTargetGetServiceAttributesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_service_attributes_error_mapper,
            request_options=request_options,
        )

    def update_service_attributes(
        self,
        x_amz_target: XAmzTargetUpdateServiceAttributesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateServiceAttributesErrorBody]:
        """Submits a request to update a specified service to add service-level attributes.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateServiceAttributes"),
            headers=[
                param[XAmzTargetUpdateServiceAttributesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_service_attributes_error_mapper,
            request_options=request_options,
        )


class AsyncServiceAttributeWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_service_attributes(
        self,
        x_amz_target: XAmzTargetAwsCloudMapServiceAttributeApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteServiceAttributesErrorBody]:
        """Deletes specific attributes associated with a service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteServiceAttributes"),
            headers=[
                param[XAmzTargetAwsCloudMapServiceAttributeApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_service_attributes_error_mapper,
            request_options=request_options,
        )

    async def get_service_attributes(
        self,
        x_amz_target: XAmzTargetGetServiceAttributesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetServiceAttributesErrorBody]:
        """Returns the attributes associated with a specified service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetServiceAttributes"),
            headers=[
                param[XAmzTargetGetServiceAttributesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_service_attributes_error_mapper,
            request_options=request_options,
        )

    async def update_service_attributes(
        self,
        x_amz_target: XAmzTargetUpdateServiceAttributesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateServiceAttributesErrorBody]:
        """Submits a request to update a specified service to add service-level attributes.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateServiceAttributes"),
            headers=[
                param[XAmzTargetUpdateServiceAttributesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_service_attributes_error_mapper,
            request_options=request_options,
        )
