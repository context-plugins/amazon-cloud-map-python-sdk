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
from ..errors.deregister_instance_error import DeregisterInstanceErrorBody, deregister_instance_error_mapper
from ..errors.discover_instances_error import DiscoverInstancesErrorBody, discover_instances_error_mapper
from ..errors.get_instance_error import GetInstanceErrorBody, get_instance_error_mapper
from ..errors.list_instances_error import ListInstancesErrorBody, list_instances_error_mapper
from ..errors.register_instance_error import RegisterInstanceErrorBody, register_instance_error_mapper
from ..models.enums.x_amz_target import XAmzTargetOrStr
from ..models.enums.x_amz_target_discover_instances import XAmzTargetDiscoverInstancesOrStr
from ..models.enums.x_amz_target_get_instance import XAmzTargetGetInstanceOrStr
from ..models.enums.x_amz_target_list_instances import XAmzTargetListInstancesOrStr
from ..models.enums.x_amz_target_register_instance import XAmzTargetRegisterInstanceOrStr
from ..server.server import Server


class Instances:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = InstancesWithRawResponse(client, server, auth)

    def deregister_instance(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes the Amazon Route 53 DNS records and health check, if any, that Cloud Map created for the specified
        instance.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DuplicateRequest; ResourceInUse InstanceNotFound; ServiceNotFound InvalidInput ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.deregister_instance(x_amz_target, request_options=request_options))

    def discover_instances(
        self, x_amz_target: XAmzTargetDiscoverInstancesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Discovers registered instances for a specified namespace and service. You can use DiscoverInstances to
        discover instances for any type of namespace. DiscoverInstances returns a randomized list of instances allowing
        customers to distribute traffic evenly across instances. For public and private DNS namespaces, you can also use
        DNS queries to discover instances.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidInput NamespaceNotFound; ServiceNotFound RequestLimitExceeded ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.discover_instances(x_amz_target, request_options=request_options))

    def get_instance(
        self, x_amz_target: XAmzTargetGetInstanceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Gets information about a specified instance.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InstanceNotFound; ServiceNotFound InvalidInput ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_instance(x_amz_target, request_options=request_options))

    def list_instances(
        self, x_amz_target: XAmzTargetListInstancesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists summary information about the instances that you registered by using a specified service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidInput ServiceNotFound ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_instances(x_amz_target, request_options=request_options))

    def register_instance(
        self, x_amz_target: XAmzTargetRegisterInstanceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates or updates one or more records and, optionally, creates a health check based on the settings in a
        specified service. When you submit a RegisterInstance request, the following occurs: For each DNS record that
        you define in the service that's specified by ServiceId, a record is created or updated in the hosted zone
        that's associated with the corresponding namespace. If the service includes HealthCheckConfig, a health check is
        created based on the settings in the health check configuration. The health check, if any, is associated with
        each of the new or updated records. One RegisterInstance request must complete before you can submit another
        request and specify the same service ID and instance ID. For more information, see CreateService. When Cloud Map
        receives a DNS query for the specified DNS name, it returns the applicable value: If the health check is
        healthy: returns all the records If the health check is unhealthy: returns the applicable value for the last
        healthy instance If you didn't specify a health check configuration: returns all the records For the current
        quota on the number of instances that you can register using the same namespace and using the same service, s

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DuplicateRequest; ResourceInUse InvalidInput; ResourceLimitExceeded ServiceNotFound ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.register_instance(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> InstancesWithRawResponse:
        return self._with_raw_response


class AsyncInstances:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncInstancesWithRawResponse(client, server, auth)

    async def deregister_instance(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Deletes the Amazon Route 53 DNS records and health check, if any, that Cloud Map created for the specified
        instance.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DuplicateRequest; ResourceInUse InstanceNotFound; ServiceNotFound InvalidInput ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.deregister_instance(x_amz_target, request_options=request_options))

    async def discover_instances(
        self,
        x_amz_target: XAmzTargetDiscoverInstancesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Discovers registered instances for a specified namespace and service. You can use DiscoverInstances to
        discover instances for any type of namespace. DiscoverInstances returns a randomized list of instances allowing
        customers to distribute traffic evenly across instances. For public and private DNS namespaces, you can also use
        DNS queries to discover instances.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidInput NamespaceNotFound; ServiceNotFound RequestLimitExceeded ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.discover_instances(x_amz_target, request_options=request_options))

    async def get_instance(
        self, x_amz_target: XAmzTargetGetInstanceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Gets information about a specified instance.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InstanceNotFound; ServiceNotFound InvalidInput ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_instance(x_amz_target, request_options=request_options))

    async def list_instances(
        self, x_amz_target: XAmzTargetListInstancesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Lists summary information about the instances that you registered by using a specified service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidInput ServiceNotFound ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_instances(x_amz_target, request_options=request_options))

    async def register_instance(
        self, x_amz_target: XAmzTargetRegisterInstanceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Creates or updates one or more records and, optionally, creates a health check based on the settings in a
        specified service. When you submit a RegisterInstance request, the following occurs: For each DNS record that
        you define in the service that's specified by ServiceId, a record is created or updated in the hosted zone
        that's associated with the corresponding namespace. If the service includes HealthCheckConfig, a health check is
        created based on the settings in the health check configuration. The health check, if any, is associated with
        each of the new or updated records. One RegisterInstance request must complete before you can submit another
        request and specify the same service ID and instance ID. For more information, see CreateService. When Cloud Map
        receives a DNS query for the specified DNS name, it returns the applicable value: If the health check is
        healthy: returns all the records If the health check is unhealthy: returns the applicable value for the last
        healthy instance If you didn't specify a health check configuration: returns all the records For the current
        quota on the number of instances that you can register using the same namespace and using the same service, s

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DuplicateRequest; ResourceInUse InvalidInput; ResourceLimitExceeded ServiceNotFound ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.register_instance(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncInstancesWithRawResponse:
        return self._with_raw_response


class InstancesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def deregister_instance(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeregisterInstanceErrorBody]:
        """Deletes the Amazon Route 53 DNS records and health check, if any, that Cloud Map created for the specified
        instance.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeregisterInstance"),
            headers=[param[XAmzTargetOrStr]("X-Amz-Target", x_amz_target), param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=deregister_instance_error_mapper,
            request_options=request_options,
        )

    def discover_instances(
        self, x_amz_target: XAmzTargetDiscoverInstancesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DiscoverInstancesErrorBody]:
        """Discovers registered instances for a specified namespace and service. You can use DiscoverInstances to
        discover instances for any type of namespace. DiscoverInstances returns a randomized list of instances allowing
        customers to distribute traffic evenly across instances. For public and private DNS namespaces, you can also use
        DNS queries to discover instances.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DiscoverInstances"),
            headers=[
                param[XAmzTargetDiscoverInstancesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=discover_instances_error_mapper,
            request_options=request_options,
        )

    def get_instance(
        self, x_amz_target: XAmzTargetGetInstanceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetInstanceErrorBody]:
        """Gets information about a specified instance.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetInstance"),
            headers=[
                param[XAmzTargetGetInstanceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_instance_error_mapper,
            request_options=request_options,
        )

    def list_instances(
        self, x_amz_target: XAmzTargetListInstancesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListInstancesErrorBody]:
        """Lists summary information about the instances that you registered by using a specified service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListInstances"),
            headers=[
                param[XAmzTargetListInstancesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_instances_error_mapper,
            request_options=request_options,
        )

    def register_instance(
        self, x_amz_target: XAmzTargetRegisterInstanceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, RegisterInstanceErrorBody]:
        """Creates or updates one or more records and, optionally, creates a health check based on the settings in a
        specified service. When you submit a RegisterInstance request, the following occurs: For each DNS record that
        you define in the service that's specified by ServiceId, a record is created or updated in the hosted zone
        that's associated with the corresponding namespace. If the service includes HealthCheckConfig, a health check is
        created based on the settings in the health check configuration. The health check, if any, is associated with
        each of the new or updated records. One RegisterInstance request must complete before you can submit another
        request and specify the same service ID and instance ID. For more information, see CreateService. When Cloud Map
        receives a DNS query for the specified DNS name, it returns the applicable value: If the health check is
        healthy: returns all the records If the health check is unhealthy: returns the applicable value for the last
        healthy instance If you didn't specify a health check configuration: returns all the records For the current
        quota on the number of instances that you can register using the same namespace and using the same service, s

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#RegisterInstance"),
            headers=[
                param[XAmzTargetRegisterInstanceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=register_instance_error_mapper,
            request_options=request_options,
        )


class AsyncInstancesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def deregister_instance(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeregisterInstanceErrorBody]:
        """Deletes the Amazon Route 53 DNS records and health check, if any, that Cloud Map created for the specified
        instance.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeregisterInstance"),
            headers=[param[XAmzTargetOrStr]("X-Amz-Target", x_amz_target), param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=deregister_instance_error_mapper,
            request_options=request_options,
        )

    async def discover_instances(
        self,
        x_amz_target: XAmzTargetDiscoverInstancesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DiscoverInstancesErrorBody]:
        """Discovers registered instances for a specified namespace and service. You can use DiscoverInstances to
        discover instances for any type of namespace. DiscoverInstances returns a randomized list of instances allowing
        customers to distribute traffic evenly across instances. For public and private DNS namespaces, you can also use
        DNS queries to discover instances.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DiscoverInstances"),
            headers=[
                param[XAmzTargetDiscoverInstancesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=discover_instances_error_mapper,
            request_options=request_options,
        )

    async def get_instance(
        self, x_amz_target: XAmzTargetGetInstanceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetInstanceErrorBody]:
        """Gets information about a specified instance.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetInstance"),
            headers=[
                param[XAmzTargetGetInstanceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_instance_error_mapper,
            request_options=request_options,
        )

    async def list_instances(
        self, x_amz_target: XAmzTargetListInstancesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListInstancesErrorBody]:
        """Lists summary information about the instances that you registered by using a specified service.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListInstances"),
            headers=[
                param[XAmzTargetListInstancesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_instances_error_mapper,
            request_options=request_options,
        )

    async def register_instance(
        self, x_amz_target: XAmzTargetRegisterInstanceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, RegisterInstanceErrorBody]:
        """Creates or updates one or more records and, optionally, creates a health check based on the settings in a
        specified service. When you submit a RegisterInstance request, the following occurs: For each DNS record that
        you define in the service that's specified by ServiceId, a record is created or updated in the hosted zone
        that's associated with the corresponding namespace. If the service includes HealthCheckConfig, a health check is
        created based on the settings in the health check configuration. The health check, if any, is associated with
        each of the new or updated records. One RegisterInstance request must complete before you can submit another
        request and specify the same service ID and instance ID. For more information, see CreateService. When Cloud Map
        receives a DNS query for the specified DNS name, it returns the applicable value: If the health check is
        healthy: returns all the records If the health check is unhealthy: returns the applicable value for the last
        healthy instance If you didn't specify a health check configuration: returns all the records For the current
        quota on the number of instances that you can register using the same namespace and using the same service, s

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#RegisterInstance"),
            headers=[
                param[XAmzTargetRegisterInstanceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=register_instance_error_mapper,
            request_options=request_options,
        )
