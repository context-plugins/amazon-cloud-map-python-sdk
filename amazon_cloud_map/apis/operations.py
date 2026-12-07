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
from ..errors.create_http_namespace_error import CreateHttpNamespaceErrorBody, create_http_namespace_error_mapper
from ..errors.create_private_dns_namespace_error import (
    CreatePrivateDnsNamespaceErrorBody,
    create_private_dns_namespace_error_mapper,
)
from ..errors.create_public_dns_namespace_error import (
    CreatePublicDnsNamespaceErrorBody,
    create_public_dns_namespace_error_mapper,
)
from ..errors.discover_instances2_error import DiscoverInstances2ErrorBody, discover_instances2_error_mapper
from ..errors.discover_instances_revision_error import (
    DiscoverInstancesRevisionErrorBody,
    discover_instances_revision_error_mapper,
)
from ..errors.get_instances_health_status_error import (
    GetInstancesHealthStatusErrorBody,
    get_instances_health_status_error_mapper,
)
from ..errors.get_operation_error import GetOperationErrorBody, get_operation_error_mapper
from ..errors.list_operations_error import ListOperationsErrorBody, list_operations_error_mapper
from ..errors.list_tags_for_resource_error import ListTagsForResourceErrorBody, list_tags_for_resource_error_mapper
from ..errors.tag_resource_error import TagResourceErrorBody, tag_resource_error_mapper
from ..errors.untag_resource_error import UntagResourceErrorBody, untag_resource_error_mapper
from ..errors.update_http_namespace_error import UpdateHttpNamespaceErrorBody, update_http_namespace_error_mapper
from ..errors.update_instance_custom_health_status_error import (
    UpdateInstanceCustomHealthStatusErrorBody,
    update_instance_custom_health_status_error_mapper,
)
from ..errors.update_private_dns_namespace_error import (
    UpdatePrivateDnsNamespaceErrorBody,
    update_private_dns_namespace_error_mapper,
)
from ..errors.update_public_dns_namespace_error import (
    UpdatePublicDnsNamespaceErrorBody,
    update_public_dns_namespace_error_mapper,
)
from ..models.enums.x_amz_target_create_http_namespace import XAmzTargetCreateHttpNamespaceOrStr
from ..models.enums.x_amz_target_create_private_dns_namespace import XAmzTargetCreatePrivateDnsNamespaceOrStr
from ..models.enums.x_amz_target_create_public_dns_namespace import XAmzTargetCreatePublicDnsNamespaceOrStr
from ..models.enums.x_amz_target_discover_instances import XAmzTargetDiscoverInstancesOrStr
from ..models.enums.x_amz_target_discover_instances_revision import XAmzTargetDiscoverInstancesRevisionOrStr
from ..models.enums.x_amz_target_get_instances_health_status import XAmzTargetGetInstancesHealthStatusOrStr
from ..models.enums.x_amz_target_get_operation import XAmzTargetGetOperationOrStr
from ..models.enums.x_amz_target_list_operations import XAmzTargetListOperationsOrStr
from ..models.enums.x_amz_target_list_tags_for_resource import XAmzTargetListTagsForResourceOrStr
from ..models.enums.x_amz_target_tag_resource import XAmzTargetTagResourceOrStr
from ..models.enums.x_amz_target_untag_resource import XAmzTargetUntagResourceOrStr
from ..models.enums.x_amz_target_update_http_namespace import XAmzTargetUpdateHttpNamespaceOrStr
from ..models.enums.x_amz_target_update_instance_custom_health_status import (
    XAmzTargetUpdateInstanceCustomHealthStatusOrStr,
)
from ..models.enums.x_amz_target_update_private_dns_namespace import XAmzTargetUpdatePrivateDnsNamespaceOrStr
from ..models.enums.x_amz_target_update_public_dns_namespace import XAmzTargetUpdatePublicDnsNamespaceOrStr
from ..server.server import Server


class Operations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = OperationsWithRawResponse(client, server, auth)

    def create_http_namespace(
        self, x_amz_target: XAmzTargetCreateHttpNamespaceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates an HTTP namespace. Service instances registered using an HTTP namespace can be discovered using a
        DiscoverInstances request but can't be discovered using DNS. For the current quota on the number of namespaces
        that you can create using the same Amazon Web Services account, see Cloud Map quotas in the Cloud Map Developer
        Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DuplicateRequest InvalidInput; NamespaceAlreadyExists; ResourceLimitExceeded; TooManyTagsException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_http_namespace(x_amz_target, request_options=request_options))

    def create_private_dns_namespace(
        self,
        x_amz_target: XAmzTargetCreatePrivateDnsNamespaceOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a private namespace based on DNS, which is visible only inside a specified Amazon VPC. The namespace
        defines your service naming scheme. For example, if you name your namespace example.com and name your service
        backend, the resulting DNS name for the service is backend.example.com. Service instances that are registered
        using a private DNS namespace can be discovered using either a DiscoverInstances request or using DNS. For the
        current quota on the number of namespaces that you can create using the same Amazon Web Services account, see
        Cloud Map quotas in the Cloud Map Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DuplicateRequest InvalidInput; NamespaceAlreadyExists; ResourceLimitExceeded; TooManyTagsException
                ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.create_private_dns_namespace(x_amz_target, request_options=request_options)
        )

    def create_public_dns_namespace(
        self,
        x_amz_target: XAmzTargetCreatePublicDnsNamespaceOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a public namespace based on DNS, which is visible on the internet. The namespace defines your service
        naming scheme. For example, if you name your namespace example.com and name your service backend, the resulting
        DNS name for the service is backend.example.com. You can discover instances that were registered with a public
        DNS namespace by using either a DiscoverInstances request or using DNS. For the current quota on the number of
        namespaces that you can create using the same Amazon Web Services account, see Cloud Map quotas in the Cloud Map
        Developer Guide. The CreatePublicDnsNamespace API operation is not supported in the Amazon Web Services GovCloud
        (US) Regions.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DuplicateRequest InvalidInput; NamespaceAlreadyExists; ResourceLimitExceeded; TooManyTagsException
                ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.create_public_dns_namespace(x_amz_target, request_options=request_options)
        )

    def discover_instances2(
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
        return unwrap(self._with_raw_response.discover_instances2(x_amz_target, request_options=request_options))

    def discover_instances_revision(
        self,
        x_amz_target: XAmzTargetDiscoverInstancesRevisionOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Discovers the increasing revision associated with an instance.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidInput NamespaceNotFound; ServiceNotFound RequestLimitExceeded ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.discover_instances_revision(x_amz_target, request_options=request_options)
        )

    def get_instances_health_status(
        self,
        x_amz_target: XAmzTargetGetInstancesHealthStatusOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Gets the current health status (Healthy, Unhealthy, or Unknown) of one or more instances that are associated
        with a specified service. There's a brief delay between when you register an instance and when the health status
        for the instance is available.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InstanceNotFound; ServiceNotFound InvalidInput ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.get_instances_health_status(x_amz_target, request_options=request_options)
        )

    def get_operation(
        self, x_amz_target: XAmzTargetGetOperationOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Gets information about any operation that returns an operation ID in the response, such as a
        CreateHttpNamespace request. To get a list of operations that match specified criteria, see ListOperations.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidInput OperationNotFound ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_operation(x_amz_target, request_options=request_options))

    def list_operations(
        self, x_amz_target: XAmzTargetListOperationsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists operations that match the criteria that you specify.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidInput ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_operations(x_amz_target, request_options=request_options))

    def list_tags_for_resource(
        self, x_amz_target: XAmzTargetListTagsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists tags for the specified resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidInput ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_tags_for_resource(x_amz_target, request_options=request_options))

    def tag_resource(
        self, x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Adds one or more tags to the specified resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidInput; TooManyTagsException ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.tag_resource(x_amz_target, request_options=request_options))

    def untag_resource(
        self, x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Removes one or more tags from the specified resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidInput ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.untag_resource(x_amz_target, request_options=request_options))

    def update_http_namespace(
        self, x_amz_target: XAmzTargetUpdateHttpNamespaceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Updates an HTTP namespace.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DuplicateRequest; ResourceInUse InvalidInput NamespaceNotFound ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_http_namespace(x_amz_target, request_options=request_options))

    def update_instance_custom_health_status(
        self,
        x_amz_target: XAmzTargetUpdateInstanceCustomHealthStatusOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Submits a request to change the health status of a custom health check to healthy or unhealthy. You can use
        UpdateInstanceCustomHealthStatus to change the status only for custom health checks, which you define using
        HealthCheckCustomConfig when you create a service. You can't use it to change the status for Route 53 health
        checks, which you define using HealthCheckConfig. For more information, see HealthCheckCustomConfig.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CustomHealthNotFound; InstanceNotFound; ServiceNotFound InvalidInput ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.update_instance_custom_health_status(x_amz_target, request_options=request_options)
        )

    def update_private_dns_namespace(
        self,
        x_amz_target: XAmzTargetUpdatePrivateDnsNamespaceOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Updates a private DNS namespace.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DuplicateRequest; ResourceInUse InvalidInput NamespaceNotFound ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.update_private_dns_namespace(x_amz_target, request_options=request_options)
        )

    def update_public_dns_namespace(
        self,
        x_amz_target: XAmzTargetUpdatePublicDnsNamespaceOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Updates a public DNS namespace.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DuplicateRequest; ResourceInUse InvalidInput NamespaceNotFound ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.update_public_dns_namespace(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> OperationsWithRawResponse:
        return self._with_raw_response


class AsyncOperations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncOperationsWithRawResponse(client, server, auth)

    async def create_http_namespace(
        self,
        x_amz_target: XAmzTargetCreateHttpNamespaceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates an HTTP namespace. Service instances registered using an HTTP namespace can be discovered using a
        DiscoverInstances request but can't be discovered using DNS. For the current quota on the number of namespaces
        that you can create using the same Amazon Web Services account, see Cloud Map quotas in the Cloud Map Developer
        Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DuplicateRequest InvalidInput; NamespaceAlreadyExists; ResourceLimitExceeded; TooManyTagsException
                ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_http_namespace(x_amz_target, request_options=request_options)
        )

    async def create_private_dns_namespace(
        self,
        x_amz_target: XAmzTargetCreatePrivateDnsNamespaceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a private namespace based on DNS, which is visible only inside a specified Amazon VPC. The namespace
        defines your service naming scheme. For example, if you name your namespace example.com and name your service
        backend, the resulting DNS name for the service is backend.example.com. Service instances that are registered
        using a private DNS namespace can be discovered using either a DiscoverInstances request or using DNS. For the
        current quota on the number of namespaces that you can create using the same Amazon Web Services account, see
        Cloud Map quotas in the Cloud Map Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DuplicateRequest InvalidInput; NamespaceAlreadyExists; ResourceLimitExceeded; TooManyTagsException
                ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_private_dns_namespace(x_amz_target, request_options=request_options)
        )

    async def create_public_dns_namespace(
        self,
        x_amz_target: XAmzTargetCreatePublicDnsNamespaceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a public namespace based on DNS, which is visible on the internet. The namespace defines your service
        naming scheme. For example, if you name your namespace example.com and name your service backend, the resulting
        DNS name for the service is backend.example.com. You can discover instances that were registered with a public
        DNS namespace by using either a DiscoverInstances request or using DNS. For the current quota on the number of
        namespaces that you can create using the same Amazon Web Services account, see Cloud Map quotas in the Cloud Map
        Developer Guide. The CreatePublicDnsNamespace API operation is not supported in the Amazon Web Services GovCloud
        (US) Regions.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DuplicateRequest InvalidInput; NamespaceAlreadyExists; ResourceLimitExceeded; TooManyTagsException
                ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_public_dns_namespace(x_amz_target, request_options=request_options)
        )

    async def discover_instances2(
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
        return unwrap(await self._with_raw_response.discover_instances2(x_amz_target, request_options=request_options))

    async def discover_instances_revision(
        self,
        x_amz_target: XAmzTargetDiscoverInstancesRevisionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Discovers the increasing revision associated with an instance.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidInput NamespaceNotFound; ServiceNotFound RequestLimitExceeded ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.discover_instances_revision(x_amz_target, request_options=request_options)
        )

    async def get_instances_health_status(
        self,
        x_amz_target: XAmzTargetGetInstancesHealthStatusOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Gets the current health status (Healthy, Unhealthy, or Unknown) of one or more instances that are associated
        with a specified service. There's a brief delay between when you register an instance and when the health status
        for the instance is available.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InstanceNotFound; ServiceNotFound InvalidInput ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_instances_health_status(x_amz_target, request_options=request_options)
        )

    async def get_operation(
        self, x_amz_target: XAmzTargetGetOperationOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Gets information about any operation that returns an operation ID in the response, such as a
        CreateHttpNamespace request. To get a list of operations that match specified criteria, see ListOperations.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidInput OperationNotFound ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_operation(x_amz_target, request_options=request_options))

    async def list_operations(
        self, x_amz_target: XAmzTargetListOperationsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Lists operations that match the criteria that you specify.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidInput ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_operations(x_amz_target, request_options=request_options))

    async def list_tags_for_resource(
        self,
        x_amz_target: XAmzTargetListTagsForResourceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists tags for the specified resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidInput ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_tags_for_resource(x_amz_target, request_options=request_options)
        )

    async def tag_resource(
        self, x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Adds one or more tags to the specified resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidInput; TooManyTagsException ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.tag_resource(x_amz_target, request_options=request_options))

    async def untag_resource(
        self, x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Removes one or more tags from the specified resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidInput ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.untag_resource(x_amz_target, request_options=request_options))

    async def update_http_namespace(
        self,
        x_amz_target: XAmzTargetUpdateHttpNamespaceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates an HTTP namespace.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DuplicateRequest; ResourceInUse InvalidInput NamespaceNotFound ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.update_http_namespace(x_amz_target, request_options=request_options)
        )

    async def update_instance_custom_health_status(
        self,
        x_amz_target: XAmzTargetUpdateInstanceCustomHealthStatusOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Submits a request to change the health status of a custom health check to healthy or unhealthy. You can use
        UpdateInstanceCustomHealthStatus to change the status only for custom health checks, which you define using
        HealthCheckCustomConfig when you create a service. You can't use it to change the status for Route 53 health
        checks, which you define using HealthCheckConfig. For more information, see HealthCheckCustomConfig.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CustomHealthNotFound; InstanceNotFound; ServiceNotFound InvalidInput ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.update_instance_custom_health_status(
                x_amz_target, request_options=request_options
            ),
        )

    async def update_private_dns_namespace(
        self,
        x_amz_target: XAmzTargetUpdatePrivateDnsNamespaceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates a private DNS namespace.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DuplicateRequest; ResourceInUse InvalidInput NamespaceNotFound ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.update_private_dns_namespace(x_amz_target, request_options=request_options)
        )

    async def update_public_dns_namespace(
        self,
        x_amz_target: XAmzTargetUpdatePublicDnsNamespaceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates a public DNS namespace.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DuplicateRequest; ResourceInUse InvalidInput NamespaceNotFound ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.update_public_dns_namespace(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncOperationsWithRawResponse:
        return self._with_raw_response


class OperationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_http_namespace(
        self, x_amz_target: XAmzTargetCreateHttpNamespaceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateHttpNamespaceErrorBody]:
        """Creates an HTTP namespace. Service instances registered using an HTTP namespace can be discovered using a
        DiscoverInstances request but can't be discovered using DNS. For the current quota on the number of namespaces
        that you can create using the same Amazon Web Services account, see Cloud Map quotas in the Cloud Map Developer
        Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateHttpNamespace"),
            headers=[
                param[XAmzTargetCreateHttpNamespaceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_http_namespace_error_mapper,
            request_options=request_options,
        )

    def create_private_dns_namespace(
        self,
        x_amz_target: XAmzTargetCreatePrivateDnsNamespaceOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreatePrivateDnsNamespaceErrorBody]:
        """Creates a private namespace based on DNS, which is visible only inside a specified Amazon VPC. The namespace
        defines your service naming scheme. For example, if you name your namespace example.com and name your service
        backend, the resulting DNS name for the service is backend.example.com. Service instances that are registered
        using a private DNS namespace can be discovered using either a DiscoverInstances request or using DNS. For the
        current quota on the number of namespaces that you can create using the same Amazon Web Services account, see
        Cloud Map quotas in the Cloud Map Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreatePrivateDnsNamespace"),
            headers=[
                param[XAmzTargetCreatePrivateDnsNamespaceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_private_dns_namespace_error_mapper,
            request_options=request_options,
        )

    def create_public_dns_namespace(
        self,
        x_amz_target: XAmzTargetCreatePublicDnsNamespaceOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreatePublicDnsNamespaceErrorBody]:
        """Creates a public namespace based on DNS, which is visible on the internet. The namespace defines your service
        naming scheme. For example, if you name your namespace example.com and name your service backend, the resulting
        DNS name for the service is backend.example.com. You can discover instances that were registered with a public
        DNS namespace by using either a DiscoverInstances request or using DNS. For the current quota on the number of
        namespaces that you can create using the same Amazon Web Services account, see Cloud Map quotas in the Cloud Map
        Developer Guide. The CreatePublicDnsNamespace API operation is not supported in the Amazon Web Services GovCloud
        (US) Regions.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreatePublicDnsNamespace"),
            headers=[
                param[XAmzTargetCreatePublicDnsNamespaceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_public_dns_namespace_error_mapper,
            request_options=request_options,
        )

    def discover_instances2(
        self, x_amz_target: XAmzTargetDiscoverInstancesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DiscoverInstances2ErrorBody]:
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
            error_mapper=discover_instances2_error_mapper,
            request_options=request_options,
        )

    def discover_instances_revision(
        self,
        x_amz_target: XAmzTargetDiscoverInstancesRevisionOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DiscoverInstancesRevisionErrorBody]:
        """Discovers the increasing revision associated with an instance.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DiscoverInstancesRevision"),
            headers=[
                param[XAmzTargetDiscoverInstancesRevisionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=discover_instances_revision_error_mapper,
            request_options=request_options,
        )

    def get_instances_health_status(
        self,
        x_amz_target: XAmzTargetGetInstancesHealthStatusOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetInstancesHealthStatusErrorBody]:
        """Gets the current health status (Healthy, Unhealthy, or Unknown) of one or more instances that are associated
        with a specified service. There's a brief delay between when you register an instance and when the health status
        for the instance is available.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetInstancesHealthStatus"),
            headers=[
                param[XAmzTargetGetInstancesHealthStatusOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_instances_health_status_error_mapper,
            request_options=request_options,
        )

    def get_operation(
        self, x_amz_target: XAmzTargetGetOperationOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetOperationErrorBody]:
        """Gets information about any operation that returns an operation ID in the response, such as a
        CreateHttpNamespace request. To get a list of operations that match specified criteria, see ListOperations.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetOperation"),
            headers=[
                param[XAmzTargetGetOperationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_operation_error_mapper,
            request_options=request_options,
        )

    def list_operations(
        self, x_amz_target: XAmzTargetListOperationsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListOperationsErrorBody]:
        """Lists operations that match the criteria that you specify.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListOperations"),
            headers=[
                param[XAmzTargetListOperationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_operations_error_mapper,
            request_options=request_options,
        )

    def list_tags_for_resource(
        self, x_amz_target: XAmzTargetListTagsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListTagsForResourceErrorBody]:
        """Lists tags for the specified resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListTagsForResource"),
            headers=[
                param[XAmzTargetListTagsForResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_tags_for_resource_error_mapper,
            request_options=request_options,
        )

    def tag_resource(
        self, x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, TagResourceErrorBody]:
        """Adds one or more tags to the specified resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#TagResource"),
            headers=[
                param[XAmzTargetTagResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=tag_resource_error_mapper,
            request_options=request_options,
        )

    def untag_resource(
        self, x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UntagResourceErrorBody]:
        """Removes one or more tags from the specified resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UntagResource"),
            headers=[
                param[XAmzTargetUntagResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=untag_resource_error_mapper,
            request_options=request_options,
        )

    def update_http_namespace(
        self, x_amz_target: XAmzTargetUpdateHttpNamespaceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateHttpNamespaceErrorBody]:
        """Updates an HTTP namespace.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateHttpNamespace"),
            headers=[
                param[XAmzTargetUpdateHttpNamespaceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_http_namespace_error_mapper,
            request_options=request_options,
        )

    def update_instance_custom_health_status(
        self,
        x_amz_target: XAmzTargetUpdateInstanceCustomHealthStatusOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateInstanceCustomHealthStatusErrorBody]:
        """Submits a request to change the health status of a custom health check to healthy or unhealthy. You can use
        UpdateInstanceCustomHealthStatus to change the status only for custom health checks, which you define using
        HealthCheckCustomConfig when you create a service. You can't use it to change the status for Route 53 health
        checks, which you define using HealthCheckConfig. For more information, see HealthCheckCustomConfig.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateInstanceCustomHealthStatus"),
            headers=[
                param[XAmzTargetUpdateInstanceCustomHealthStatusOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_instance_custom_health_status_error_mapper,
            request_options=request_options,
        )

    def update_private_dns_namespace(
        self,
        x_amz_target: XAmzTargetUpdatePrivateDnsNamespaceOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdatePrivateDnsNamespaceErrorBody]:
        """Updates a private DNS namespace.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdatePrivateDnsNamespace"),
            headers=[
                param[XAmzTargetUpdatePrivateDnsNamespaceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_private_dns_namespace_error_mapper,
            request_options=request_options,
        )

    def update_public_dns_namespace(
        self,
        x_amz_target: XAmzTargetUpdatePublicDnsNamespaceOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdatePublicDnsNamespaceErrorBody]:
        """Updates a public DNS namespace.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdatePublicDnsNamespace"),
            headers=[
                param[XAmzTargetUpdatePublicDnsNamespaceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_public_dns_namespace_error_mapper,
            request_options=request_options,
        )


class AsyncOperationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_http_namespace(
        self,
        x_amz_target: XAmzTargetCreateHttpNamespaceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateHttpNamespaceErrorBody]:
        """Creates an HTTP namespace. Service instances registered using an HTTP namespace can be discovered using a
        DiscoverInstances request but can't be discovered using DNS. For the current quota on the number of namespaces
        that you can create using the same Amazon Web Services account, see Cloud Map quotas in the Cloud Map Developer
        Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateHttpNamespace"),
            headers=[
                param[XAmzTargetCreateHttpNamespaceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_http_namespace_error_mapper,
            request_options=request_options,
        )

    async def create_private_dns_namespace(
        self,
        x_amz_target: XAmzTargetCreatePrivateDnsNamespaceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreatePrivateDnsNamespaceErrorBody]:
        """Creates a private namespace based on DNS, which is visible only inside a specified Amazon VPC. The namespace
        defines your service naming scheme. For example, if you name your namespace example.com and name your service
        backend, the resulting DNS name for the service is backend.example.com. Service instances that are registered
        using a private DNS namespace can be discovered using either a DiscoverInstances request or using DNS. For the
        current quota on the number of namespaces that you can create using the same Amazon Web Services account, see
        Cloud Map quotas in the Cloud Map Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreatePrivateDnsNamespace"),
            headers=[
                param[XAmzTargetCreatePrivateDnsNamespaceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_private_dns_namespace_error_mapper,
            request_options=request_options,
        )

    async def create_public_dns_namespace(
        self,
        x_amz_target: XAmzTargetCreatePublicDnsNamespaceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreatePublicDnsNamespaceErrorBody]:
        """Creates a public namespace based on DNS, which is visible on the internet. The namespace defines your service
        naming scheme. For example, if you name your namespace example.com and name your service backend, the resulting
        DNS name for the service is backend.example.com. You can discover instances that were registered with a public
        DNS namespace by using either a DiscoverInstances request or using DNS. For the current quota on the number of
        namespaces that you can create using the same Amazon Web Services account, see Cloud Map quotas in the Cloud Map
        Developer Guide. The CreatePublicDnsNamespace API operation is not supported in the Amazon Web Services GovCloud
        (US) Regions.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreatePublicDnsNamespace"),
            headers=[
                param[XAmzTargetCreatePublicDnsNamespaceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_public_dns_namespace_error_mapper,
            request_options=request_options,
        )

    async def discover_instances2(
        self,
        x_amz_target: XAmzTargetDiscoverInstancesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DiscoverInstances2ErrorBody]:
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
            error_mapper=discover_instances2_error_mapper,
            request_options=request_options,
        )

    async def discover_instances_revision(
        self,
        x_amz_target: XAmzTargetDiscoverInstancesRevisionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DiscoverInstancesRevisionErrorBody]:
        """Discovers the increasing revision associated with an instance.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DiscoverInstancesRevision"),
            headers=[
                param[XAmzTargetDiscoverInstancesRevisionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=discover_instances_revision_error_mapper,
            request_options=request_options,
        )

    async def get_instances_health_status(
        self,
        x_amz_target: XAmzTargetGetInstancesHealthStatusOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetInstancesHealthStatusErrorBody]:
        """Gets the current health status (Healthy, Unhealthy, or Unknown) of one or more instances that are associated
        with a specified service. There's a brief delay between when you register an instance and when the health status
        for the instance is available.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetInstancesHealthStatus"),
            headers=[
                param[XAmzTargetGetInstancesHealthStatusOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_instances_health_status_error_mapper,
            request_options=request_options,
        )

    async def get_operation(
        self, x_amz_target: XAmzTargetGetOperationOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetOperationErrorBody]:
        """Gets information about any operation that returns an operation ID in the response, such as a
        CreateHttpNamespace request. To get a list of operations that match specified criteria, see ListOperations.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetOperation"),
            headers=[
                param[XAmzTargetGetOperationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_operation_error_mapper,
            request_options=request_options,
        )

    async def list_operations(
        self, x_amz_target: XAmzTargetListOperationsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListOperationsErrorBody]:
        """Lists operations that match the criteria that you specify.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListOperations"),
            headers=[
                param[XAmzTargetListOperationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_operations_error_mapper,
            request_options=request_options,
        )

    async def list_tags_for_resource(
        self,
        x_amz_target: XAmzTargetListTagsForResourceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListTagsForResourceErrorBody]:
        """Lists tags for the specified resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListTagsForResource"),
            headers=[
                param[XAmzTargetListTagsForResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_tags_for_resource_error_mapper,
            request_options=request_options,
        )

    async def tag_resource(
        self, x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, TagResourceErrorBody]:
        """Adds one or more tags to the specified resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#TagResource"),
            headers=[
                param[XAmzTargetTagResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=tag_resource_error_mapper,
            request_options=request_options,
        )

    async def untag_resource(
        self, x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, UntagResourceErrorBody]:
        """Removes one or more tags from the specified resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UntagResource"),
            headers=[
                param[XAmzTargetUntagResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=untag_resource_error_mapper,
            request_options=request_options,
        )

    async def update_http_namespace(
        self,
        x_amz_target: XAmzTargetUpdateHttpNamespaceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateHttpNamespaceErrorBody]:
        """Updates an HTTP namespace.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateHttpNamespace"),
            headers=[
                param[XAmzTargetUpdateHttpNamespaceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_http_namespace_error_mapper,
            request_options=request_options,
        )

    async def update_instance_custom_health_status(
        self,
        x_amz_target: XAmzTargetUpdateInstanceCustomHealthStatusOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateInstanceCustomHealthStatusErrorBody]:
        """Submits a request to change the health status of a custom health check to healthy or unhealthy. You can use
        UpdateInstanceCustomHealthStatus to change the status only for custom health checks, which you define using
        HealthCheckCustomConfig when you create a service. You can't use it to change the status for Route 53 health
        checks, which you define using HealthCheckConfig. For more information, see HealthCheckCustomConfig.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateInstanceCustomHealthStatus"),
            headers=[
                param[XAmzTargetUpdateInstanceCustomHealthStatusOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_instance_custom_health_status_error_mapper,
            request_options=request_options,
        )

    async def update_private_dns_namespace(
        self,
        x_amz_target: XAmzTargetUpdatePrivateDnsNamespaceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdatePrivateDnsNamespaceErrorBody]:
        """Updates a private DNS namespace.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdatePrivateDnsNamespace"),
            headers=[
                param[XAmzTargetUpdatePrivateDnsNamespaceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_private_dns_namespace_error_mapper,
            request_options=request_options,
        )

    async def update_public_dns_namespace(
        self,
        x_amz_target: XAmzTargetUpdatePublicDnsNamespaceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdatePublicDnsNamespaceErrorBody]:
        """Updates a public DNS namespace.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdatePublicDnsNamespace"),
            headers=[
                param[XAmzTargetUpdatePublicDnsNamespaceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_public_dns_namespace_error_mapper,
            request_options=request_options,
        )
