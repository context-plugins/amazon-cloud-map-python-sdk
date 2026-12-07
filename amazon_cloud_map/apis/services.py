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
from ..errors.create_service_error import CreateServiceErrorBody, create_service_error_mapper
from ..errors.delete_service_error import DeleteServiceErrorBody, delete_service_error_mapper
from ..errors.get_service_error import GetServiceErrorBody, get_service_error_mapper
from ..errors.list_services_error import ListServicesErrorBody, list_services_error_mapper
from ..errors.update_service_error import UpdateServiceErrorBody, update_service_error_mapper
from ..models.enums.x_amz_target_aws_cloud_map_services_api import XAmzTargetAwsCloudMapServicesApiOrStr
from ..models.enums.x_amz_target_delete_service import XAmzTargetDeleteServiceOrStr
from ..models.enums.x_amz_target_get_service import XAmzTargetGetServiceOrStr
from ..models.enums.x_amz_target_list_services import XAmzTargetListServicesOrStr
from ..models.enums.x_amz_target_update_service import XAmzTargetUpdateServiceOrStr
from ..server.server import Server


class Services:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ServicesWithRawResponse(client, server, auth)

    def create_service(
        self,
        x_amz_target: XAmzTargetAwsCloudMapServicesApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a service. This action defines the configuration for the following entities: For public and private
        DNS namespaces, one of the following combinations of DNS records in Amazon Route 53: A AAAA A and AAAA SRV CNAME
        Optionally, a health check After you create the service, you can submit a RegisterInstance request, and Cloud
        Map uses the values in the configuration to create the specified entities. For the current quota on the number
        of instances that you can register using the same namespace and using the same service, see Cloud Map quotas in
        the Cloud Map Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidInput; ResourceLimitExceeded; ServiceAlreadyExists; TooManyTagsException NamespaceNotFound
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_service(x_amz_target, request_options=request_options))

    def delete_service(
        self, x_amz_target: XAmzTargetDeleteServiceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes a specified service and all associated service attributes. If the service still contains one or more
        registered instances, the request fails.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidInput ResourceInUse ServiceNotFound ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_service(x_amz_target, request_options=request_options))

    def get_service(
        self, x_amz_target: XAmzTargetGetServiceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Gets the settings for a specified service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidInput ServiceNotFound ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_service(x_amz_target, request_options=request_options))

    def list_services(
        self, x_amz_target: XAmzTargetListServicesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists summary information for all the services that are associated with one or more namespaces.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidInput ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_services(x_amz_target, request_options=request_options))

    def update_service(
        self, x_amz_target: XAmzTargetUpdateServiceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Submits a request to perform the following operations: Update the TTL setting for existing DnsRecords
        configurations Add, update, or delete HealthCheckConfig for a specified service You can't add, update, or delete
        a HealthCheckCustomConfig configuration. For public and private DNS namespaces, note the following: If you omit
        any existing DnsRecords or HealthCheckConfig configurations from an UpdateService request, the configurations
        are deleted from the service. If you omit an existing HealthCheckCustomConfig configuration from an
        UpdateService request, the configuration isn't deleted from the service. You can't call UpdateService and update
        settings in the following scenarios: When the service is associated with an HTTP namespace When the service is
        associated with a shared namespace and contains instances that were registered by Amazon Web Services accounts
        other than the account making the UpdateService call When you update settings for a service, Cloud Map also
        updates the corresponding settings in all the records and health checks that were created by using the specified
        service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DuplicateRequest InvalidInput ServiceNotFound ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_service(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> ServicesWithRawResponse:
        return self._with_raw_response


class AsyncServices:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncServicesWithRawResponse(client, server, auth)

    async def create_service(
        self,
        x_amz_target: XAmzTargetAwsCloudMapServicesApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a service. This action defines the configuration for the following entities: For public and private
        DNS namespaces, one of the following combinations of DNS records in Amazon Route 53: A AAAA A and AAAA SRV CNAME
        Optionally, a health check After you create the service, you can submit a RegisterInstance request, and Cloud
        Map uses the values in the configuration to create the specified entities. For the current quota on the number
        of instances that you can register using the same namespace and using the same service, see Cloud Map quotas in
        the Cloud Map Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidInput; ResourceLimitExceeded; ServiceAlreadyExists; TooManyTagsException NamespaceNotFound
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_service(x_amz_target, request_options=request_options))

    async def delete_service(
        self, x_amz_target: XAmzTargetDeleteServiceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Deletes a specified service and all associated service attributes. If the service still contains one or more
        registered instances, the request fails.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidInput ResourceInUse ServiceNotFound ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_service(x_amz_target, request_options=request_options))

    async def get_service(
        self, x_amz_target: XAmzTargetGetServiceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Gets the settings for a specified service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidInput ServiceNotFound ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_service(x_amz_target, request_options=request_options))

    async def list_services(
        self, x_amz_target: XAmzTargetListServicesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Lists summary information for all the services that are associated with one or more namespaces.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidInput ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_services(x_amz_target, request_options=request_options))

    async def update_service(
        self, x_amz_target: XAmzTargetUpdateServiceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Submits a request to perform the following operations: Update the TTL setting for existing DnsRecords
        configurations Add, update, or delete HealthCheckConfig for a specified service You can't add, update, or delete
        a HealthCheckCustomConfig configuration. For public and private DNS namespaces, note the following: If you omit
        any existing DnsRecords or HealthCheckConfig configurations from an UpdateService request, the configurations
        are deleted from the service. If you omit an existing HealthCheckCustomConfig configuration from an
        UpdateService request, the configuration isn't deleted from the service. You can't call UpdateService and update
        settings in the following scenarios: When the service is associated with an HTTP namespace When the service is
        associated with a shared namespace and contains instances that were registered by Amazon Web Services accounts
        other than the account making the UpdateService call When you update settings for a service, Cloud Map also
        updates the corresponding settings in all the records and health checks that were created by using the specified
        service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DuplicateRequest InvalidInput ServiceNotFound ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.update_service(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncServicesWithRawResponse:
        return self._with_raw_response


class ServicesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_service(
        self,
        x_amz_target: XAmzTargetAwsCloudMapServicesApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateServiceErrorBody]:
        """Creates a service. This action defines the configuration for the following entities: For public and private
        DNS namespaces, one of the following combinations of DNS records in Amazon Route 53: A AAAA A and AAAA SRV CNAME
        Optionally, a health check After you create the service, you can submit a RegisterInstance request, and Cloud
        Map uses the values in the configuration to create the specified entities. For the current quota on the number
        of instances that you can register using the same namespace and using the same service, see Cloud Map quotas in
        the Cloud Map Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateService"),
            headers=[
                param[XAmzTargetAwsCloudMapServicesApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_service_error_mapper,
            request_options=request_options,
        )

    def delete_service(
        self, x_amz_target: XAmzTargetDeleteServiceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteServiceErrorBody]:
        """Deletes a specified service and all associated service attributes. If the service still contains one or more
        registered instances, the request fails.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteService"),
            headers=[
                param[XAmzTargetDeleteServiceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_service_error_mapper,
            request_options=request_options,
        )

    def get_service(
        self, x_amz_target: XAmzTargetGetServiceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetServiceErrorBody]:
        """Gets the settings for a specified service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetService"),
            headers=[
                param[XAmzTargetGetServiceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_service_error_mapper,
            request_options=request_options,
        )

    def list_services(
        self, x_amz_target: XAmzTargetListServicesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListServicesErrorBody]:
        """Lists summary information for all the services that are associated with one or more namespaces.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListServices"),
            headers=[
                param[XAmzTargetListServicesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_services_error_mapper,
            request_options=request_options,
        )

    def update_service(
        self, x_amz_target: XAmzTargetUpdateServiceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateServiceErrorBody]:
        """Submits a request to perform the following operations: Update the TTL setting for existing DnsRecords
        configurations Add, update, or delete HealthCheckConfig for a specified service You can't add, update, or delete
        a HealthCheckCustomConfig configuration. For public and private DNS namespaces, note the following: If you omit
        any existing DnsRecords or HealthCheckConfig configurations from an UpdateService request, the configurations
        are deleted from the service. If you omit an existing HealthCheckCustomConfig configuration from an
        UpdateService request, the configuration isn't deleted from the service. You can't call UpdateService and update
        settings in the following scenarios: When the service is associated with an HTTP namespace When the service is
        associated with a shared namespace and contains instances that were registered by Amazon Web Services accounts
        other than the account making the UpdateService call When you update settings for a service, Cloud Map also
        updates the corresponding settings in all the records and health checks that were created by using the specified
        service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateService"),
            headers=[
                param[XAmzTargetUpdateServiceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_service_error_mapper,
            request_options=request_options,
        )


class AsyncServicesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_service(
        self,
        x_amz_target: XAmzTargetAwsCloudMapServicesApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateServiceErrorBody]:
        """Creates a service. This action defines the configuration for the following entities: For public and private
        DNS namespaces, one of the following combinations of DNS records in Amazon Route 53: A AAAA A and AAAA SRV CNAME
        Optionally, a health check After you create the service, you can submit a RegisterInstance request, and Cloud
        Map uses the values in the configuration to create the specified entities. For the current quota on the number
        of instances that you can register using the same namespace and using the same service, see Cloud Map quotas in
        the Cloud Map Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateService"),
            headers=[
                param[XAmzTargetAwsCloudMapServicesApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_service_error_mapper,
            request_options=request_options,
        )

    async def delete_service(
        self, x_amz_target: XAmzTargetDeleteServiceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteServiceErrorBody]:
        """Deletes a specified service and all associated service attributes. If the service still contains one or more
        registered instances, the request fails.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteService"),
            headers=[
                param[XAmzTargetDeleteServiceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_service_error_mapper,
            request_options=request_options,
        )

    async def get_service(
        self, x_amz_target: XAmzTargetGetServiceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetServiceErrorBody]:
        """Gets the settings for a specified service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetService"),
            headers=[
                param[XAmzTargetGetServiceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_service_error_mapper,
            request_options=request_options,
        )

    async def list_services(
        self, x_amz_target: XAmzTargetListServicesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListServicesErrorBody]:
        """Lists summary information for all the services that are associated with one or more namespaces.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListServices"),
            headers=[
                param[XAmzTargetListServicesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_services_error_mapper,
            request_options=request_options,
        )

    async def update_service(
        self, x_amz_target: XAmzTargetUpdateServiceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateServiceErrorBody]:
        """Submits a request to perform the following operations: Update the TTL setting for existing DnsRecords
        configurations Add, update, or delete HealthCheckConfig for a specified service You can't add, update, or delete
        a HealthCheckCustomConfig configuration. For public and private DNS namespaces, note the following: If you omit
        any existing DnsRecords or HealthCheckConfig configurations from an UpdateService request, the configurations
        are deleted from the service. If you omit an existing HealthCheckCustomConfig configuration from an
        UpdateService request, the configuration isn't deleted from the service. You can't call UpdateService and update
        settings in the following scenarios: When the service is associated with an HTTP namespace When the service is
        associated with a shared namespace and contains instances that were registered by Amazon Web Services accounts
        other than the account making the UpdateService call When you update settings for a service, Cloud Map also
        updates the corresponding settings in all the records and health checks that were created by using the specified
        service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateService"),
            headers=[
                param[XAmzTargetUpdateServiceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_service_error_mapper,
            request_options=request_options,
        )
