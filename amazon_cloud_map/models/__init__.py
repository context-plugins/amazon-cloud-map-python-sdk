from . import enums
from .create_http_namespace_request import CreateHttpNamespaceRequest, CreateHttpNamespaceRequestDict
from .create_http_namespace_response import CreateHttpNamespaceResponse, CreateHttpNamespaceResponseDict
from .create_private_dns_namespace_request import CreatePrivateDnsNamespaceRequest, CreatePrivateDnsNamespaceRequestDict
from .create_private_dns_namespace_response import (
    CreatePrivateDnsNamespaceResponse,
    CreatePrivateDnsNamespaceResponseDict,
)
from .create_public_dns_namespace_request import CreatePublicDnsNamespaceRequest, CreatePublicDnsNamespaceRequestDict
from .create_public_dns_namespace_response import CreatePublicDnsNamespaceResponse, CreatePublicDnsNamespaceResponseDict
from .create_service_request import CreateServiceRequest, CreateServiceRequestDict
from .create_service_response import CreateServiceResponse, CreateServiceResponseDict
from .custom_health_not_found import CustomHealthNotFound, CustomHealthNotFoundDict
from .custom_health_not_found_error import CustomHealthNotFoundError, CustomHealthNotFoundErrorDict
from .delete_namespace_request import DeleteNamespaceRequest, DeleteNamespaceRequestDict
from .delete_namespace_response import DeleteNamespaceResponse, DeleteNamespaceResponseDict
from .delete_service_attributes_request import DeleteServiceAttributesRequest, DeleteServiceAttributesRequestDict
from .delete_service_request import DeleteServiceRequest, DeleteServiceRequestDict
from .deregister_instance_request import DeregisterInstanceRequest, DeregisterInstanceRequestDict
from .deregister_instance_response import DeregisterInstanceResponse, DeregisterInstanceResponseDict
from .discover_instances_request import DiscoverInstancesRequest, DiscoverInstancesRequestDict
from .discover_instances_response import DiscoverInstancesResponse, DiscoverInstancesResponseDict
from .discover_instances_revision_request import DiscoverInstancesRevisionRequest, DiscoverInstancesRevisionRequestDict
from .discover_instances_revision_response import (
    DiscoverInstancesRevisionResponse,
    DiscoverInstancesRevisionResponseDict,
)
from .dns_config import DnsConfig, DnsConfigDict
from .dns_config_change import DnsConfigChange, DnsConfigChangeDict
from .dns_properties import DnsProperties, DnsPropertiesDict
from .dns_record import DnsRecord, DnsRecordDict
from .duplicate_request import DuplicateRequest, DuplicateRequestDict
from .duplicate_request_error import DuplicateRequestError, DuplicateRequestErrorDict
from .get_instance_request import GetInstanceRequest, GetInstanceRequestDict
from .get_instance_response import GetInstanceResponse, GetInstanceResponseDict
from .get_instances_health_status_request import GetInstancesHealthStatusRequest, GetInstancesHealthStatusRequestDict
from .get_instances_health_status_response import GetInstancesHealthStatusResponse, GetInstancesHealthStatusResponseDict
from .get_namespace_request import GetNamespaceRequest, GetNamespaceRequestDict
from .get_namespace_response import GetNamespaceResponse, GetNamespaceResponseDict
from .get_operation_request import GetOperationRequest, GetOperationRequestDict
from .get_operation_response import GetOperationResponse, GetOperationResponseDict
from .get_service_attributes_request import GetServiceAttributesRequest, GetServiceAttributesRequestDict
from .get_service_attributes_response import GetServiceAttributesResponse, GetServiceAttributesResponseDict
from .get_service_request import GetServiceRequest, GetServiceRequestDict
from .get_service_response import GetServiceResponse, GetServiceResponseDict
from .health_check_config import HealthCheckConfig, HealthCheckConfigDict
from .health_check_custom_config import HealthCheckCustomConfig, HealthCheckCustomConfigDict
from .http_instance_summary import HttpInstanceSummary, HttpInstanceSummaryDict
from .http_namespace_change import HttpNamespaceChange, HttpNamespaceChangeDict
from .http_properties import HttpProperties, HttpPropertiesDict
from .instance import Instance, InstanceDict
from .instance_not_found import InstanceNotFound, InstanceNotFoundDict
from .instance_not_found_error import InstanceNotFoundError, InstanceNotFoundErrorDict
from .instance_summary import InstanceSummary, InstanceSummaryDict
from .invalid_input import InvalidInput, InvalidInputDict
from .invalid_input_error import InvalidInputError, InvalidInputErrorDict
from .list_instances_request import ListInstancesRequest, ListInstancesRequestDict
from .list_instances_response import ListInstancesResponse, ListInstancesResponseDict
from .list_namespaces_request import ListNamespacesRequest, ListNamespacesRequestDict
from .list_namespaces_response import ListNamespacesResponse, ListNamespacesResponseDict
from .list_operations_request import ListOperationsRequest, ListOperationsRequestDict
from .list_operations_response import ListOperationsResponse, ListOperationsResponseDict
from .list_services_request import ListServicesRequest, ListServicesRequestDict
from .list_services_response import ListServicesResponse, ListServicesResponseDict
from .list_tags_for_resource_request import ListTagsForResourceRequest, ListTagsForResourceRequestDict
from .list_tags_for_resource_response import ListTagsForResourceResponse, ListTagsForResourceResponseDict
from .namespace import Namespace, NamespaceDict
from .namespace_filter import NamespaceFilter, NamespaceFilterDict
from .namespace_not_found import NamespaceNotFound, NamespaceNotFoundDict
from .namespace_not_found_error import NamespaceNotFoundError, NamespaceNotFoundErrorDict
from .namespace_properties import NamespaceProperties, NamespacePropertiesDict
from .namespace_summary import NamespaceSummary, NamespaceSummaryDict
from .operation import Operation, OperationDict
from .operation_filter import OperationFilter, OperationFilterDict
from .operation_not_found import OperationNotFound, OperationNotFoundDict
from .operation_not_found_error import OperationNotFoundError, OperationNotFoundErrorDict
from .operation_summary import OperationSummary, OperationSummaryDict
from .private_dns_namespace_change import PrivateDnsNamespaceChange, PrivateDnsNamespaceChangeDict
from .private_dns_namespace_properties import PrivateDnsNamespaceProperties, PrivateDnsNamespacePropertiesDict
from .private_dns_namespace_properties_change import (
    PrivateDnsNamespacePropertiesChange,
    PrivateDnsNamespacePropertiesChangeDict,
)
from .private_dns_properties_mutable import PrivateDnsPropertiesMutable, PrivateDnsPropertiesMutableDict
from .private_dns_properties_mutable_change import (
    PrivateDnsPropertiesMutableChange,
    PrivateDnsPropertiesMutableChangeDict,
)
from .public_dns_namespace_change import PublicDnsNamespaceChange, PublicDnsNamespaceChangeDict
from .public_dns_namespace_properties import PublicDnsNamespaceProperties, PublicDnsNamespacePropertiesDict
from .public_dns_namespace_properties_change import (
    PublicDnsNamespacePropertiesChange,
    PublicDnsNamespacePropertiesChangeDict,
)
from .public_dns_properties_mutable import PublicDnsPropertiesMutable, PublicDnsPropertiesMutableDict
from .public_dns_properties_mutable_change import PublicDnsPropertiesMutableChange, PublicDnsPropertiesMutableChangeDict
from .register_instance_request import RegisterInstanceRequest, RegisterInstanceRequestDict
from .register_instance_response import RegisterInstanceResponse, RegisterInstanceResponseDict
from .request_limit_exceeded import RequestLimitExceeded, RequestLimitExceededDict
from .request_limit_exceeded_error import RequestLimitExceededError, RequestLimitExceededErrorDict
from .resource_in_use import ResourceInUse, ResourceInUseDict
from .resource_in_use_error import ResourceInUseError, ResourceInUseErrorDict
from .resource_not_found_exception import ResourceNotFoundException, ResourceNotFoundExceptionDict
from .resource_not_found_exception_error import ResourceNotFoundExceptionError, ResourceNotFoundExceptionErrorDict
from .service import Service, ServiceDict
from .service_attributes import ServiceAttributes, ServiceAttributesDict
from .service_change import ServiceChange, ServiceChangeDict
from .service_filter import ServiceFilter, ServiceFilterDict
from .service_not_found import ServiceNotFound, ServiceNotFoundDict
from .service_not_found_error import ServiceNotFoundError, ServiceNotFoundErrorDict
from .service_summary import ServiceSummary, ServiceSummaryDict
from .soa import Soa, SoaDict
from .soa_change import SoaChange, SoaChangeDict
from .tag_model import TagModel, TagModelDict
from .tag_resource_request import TagResourceRequest, TagResourceRequestDict
from .untag_resource_request import UntagResourceRequest, UntagResourceRequestDict
from .update_http_namespace_request import UpdateHttpNamespaceRequest, UpdateHttpNamespaceRequestDict
from .update_http_namespace_response import UpdateHttpNamespaceResponse, UpdateHttpNamespaceResponseDict
from .update_instance_custom_health_status_request import (
    UpdateInstanceCustomHealthStatusRequest,
    UpdateInstanceCustomHealthStatusRequestDict,
)
from .update_private_dns_namespace_request import UpdatePrivateDnsNamespaceRequest, UpdatePrivateDnsNamespaceRequestDict
from .update_private_dns_namespace_response import (
    UpdatePrivateDnsNamespaceResponse,
    UpdatePrivateDnsNamespaceResponseDict,
)
from .update_public_dns_namespace_request import UpdatePublicDnsNamespaceRequest, UpdatePublicDnsNamespaceRequestDict
from .update_public_dns_namespace_response import UpdatePublicDnsNamespaceResponse, UpdatePublicDnsNamespaceResponseDict
from .update_service_attributes_request import UpdateServiceAttributesRequest, UpdateServiceAttributesRequestDict
from .update_service_request import UpdateServiceRequest, UpdateServiceRequestDict
from .update_service_response import UpdateServiceResponse, UpdateServiceResponseDict

__all__ = [
    "enums",
    "CreateHttpNamespaceRequest",
    "CreateHttpNamespaceRequestDict",
    "CreateHttpNamespaceResponse",
    "CreateHttpNamespaceResponseDict",
    "CreatePrivateDnsNamespaceRequest",
    "CreatePrivateDnsNamespaceRequestDict",
    "CreatePrivateDnsNamespaceResponse",
    "CreatePrivateDnsNamespaceResponseDict",
    "CreatePublicDnsNamespaceRequest",
    "CreatePublicDnsNamespaceRequestDict",
    "CreatePublicDnsNamespaceResponse",
    "CreatePublicDnsNamespaceResponseDict",
    "CreateServiceRequest",
    "CreateServiceRequestDict",
    "CreateServiceResponse",
    "CreateServiceResponseDict",
    "CustomHealthNotFound",
    "CustomHealthNotFoundDict",
    "CustomHealthNotFoundError",
    "CustomHealthNotFoundErrorDict",
    "DeleteNamespaceRequest",
    "DeleteNamespaceRequestDict",
    "DeleteNamespaceResponse",
    "DeleteNamespaceResponseDict",
    "DeleteServiceAttributesRequest",
    "DeleteServiceAttributesRequestDict",
    "DeleteServiceRequest",
    "DeleteServiceRequestDict",
    "DeregisterInstanceRequest",
    "DeregisterInstanceRequestDict",
    "DeregisterInstanceResponse",
    "DeregisterInstanceResponseDict",
    "DiscoverInstancesRequest",
    "DiscoverInstancesRequestDict",
    "DiscoverInstancesResponse",
    "DiscoverInstancesResponseDict",
    "DiscoverInstancesRevisionRequest",
    "DiscoverInstancesRevisionRequestDict",
    "DiscoverInstancesRevisionResponse",
    "DiscoverInstancesRevisionResponseDict",
    "DnsConfig",
    "DnsConfigChange",
    "DnsConfigChangeDict",
    "DnsConfigDict",
    "DnsProperties",
    "DnsPropertiesDict",
    "DnsRecord",
    "DnsRecordDict",
    "DuplicateRequest",
    "DuplicateRequestDict",
    "DuplicateRequestError",
    "DuplicateRequestErrorDict",
    "GetInstanceRequest",
    "GetInstanceRequestDict",
    "GetInstanceResponse",
    "GetInstanceResponseDict",
    "GetInstancesHealthStatusRequest",
    "GetInstancesHealthStatusRequestDict",
    "GetInstancesHealthStatusResponse",
    "GetInstancesHealthStatusResponseDict",
    "GetNamespaceRequest",
    "GetNamespaceRequestDict",
    "GetNamespaceResponse",
    "GetNamespaceResponseDict",
    "GetOperationRequest",
    "GetOperationRequestDict",
    "GetOperationResponse",
    "GetOperationResponseDict",
    "GetServiceAttributesRequest",
    "GetServiceAttributesRequestDict",
    "GetServiceAttributesResponse",
    "GetServiceAttributesResponseDict",
    "GetServiceRequest",
    "GetServiceRequestDict",
    "GetServiceResponse",
    "GetServiceResponseDict",
    "HealthCheckConfig",
    "HealthCheckConfigDict",
    "HealthCheckCustomConfig",
    "HealthCheckCustomConfigDict",
    "HttpInstanceSummary",
    "HttpInstanceSummaryDict",
    "HttpNamespaceChange",
    "HttpNamespaceChangeDict",
    "HttpProperties",
    "HttpPropertiesDict",
    "Instance",
    "InstanceDict",
    "InstanceNotFound",
    "InstanceNotFoundDict",
    "InstanceNotFoundError",
    "InstanceNotFoundErrorDict",
    "InstanceSummary",
    "InstanceSummaryDict",
    "InvalidInput",
    "InvalidInputDict",
    "InvalidInputError",
    "InvalidInputErrorDict",
    "ListInstancesRequest",
    "ListInstancesRequestDict",
    "ListInstancesResponse",
    "ListInstancesResponseDict",
    "ListNamespacesRequest",
    "ListNamespacesRequestDict",
    "ListNamespacesResponse",
    "ListNamespacesResponseDict",
    "ListOperationsRequest",
    "ListOperationsRequestDict",
    "ListOperationsResponse",
    "ListOperationsResponseDict",
    "ListServicesRequest",
    "ListServicesRequestDict",
    "ListServicesResponse",
    "ListServicesResponseDict",
    "ListTagsForResourceRequest",
    "ListTagsForResourceRequestDict",
    "ListTagsForResourceResponse",
    "ListTagsForResourceResponseDict",
    "Namespace",
    "NamespaceDict",
    "NamespaceFilter",
    "NamespaceFilterDict",
    "NamespaceNotFound",
    "NamespaceNotFoundDict",
    "NamespaceNotFoundError",
    "NamespaceNotFoundErrorDict",
    "NamespaceProperties",
    "NamespacePropertiesDict",
    "NamespaceSummary",
    "NamespaceSummaryDict",
    "Operation",
    "OperationDict",
    "OperationFilter",
    "OperationFilterDict",
    "OperationNotFound",
    "OperationNotFoundDict",
    "OperationNotFoundError",
    "OperationNotFoundErrorDict",
    "OperationSummary",
    "OperationSummaryDict",
    "PrivateDnsNamespaceChange",
    "PrivateDnsNamespaceChangeDict",
    "PrivateDnsNamespaceProperties",
    "PrivateDnsNamespacePropertiesChange",
    "PrivateDnsNamespacePropertiesChangeDict",
    "PrivateDnsNamespacePropertiesDict",
    "PrivateDnsPropertiesMutable",
    "PrivateDnsPropertiesMutableChange",
    "PrivateDnsPropertiesMutableChangeDict",
    "PrivateDnsPropertiesMutableDict",
    "PublicDnsNamespaceChange",
    "PublicDnsNamespaceChangeDict",
    "PublicDnsNamespaceProperties",
    "PublicDnsNamespacePropertiesChange",
    "PublicDnsNamespacePropertiesChangeDict",
    "PublicDnsNamespacePropertiesDict",
    "PublicDnsPropertiesMutable",
    "PublicDnsPropertiesMutableChange",
    "PublicDnsPropertiesMutableChangeDict",
    "PublicDnsPropertiesMutableDict",
    "RegisterInstanceRequest",
    "RegisterInstanceRequestDict",
    "RegisterInstanceResponse",
    "RegisterInstanceResponseDict",
    "RequestLimitExceeded",
    "RequestLimitExceededDict",
    "RequestLimitExceededError",
    "RequestLimitExceededErrorDict",
    "ResourceInUse",
    "ResourceInUseDict",
    "ResourceInUseError",
    "ResourceInUseErrorDict",
    "ResourceNotFoundException",
    "ResourceNotFoundExceptionDict",
    "ResourceNotFoundExceptionError",
    "ResourceNotFoundExceptionErrorDict",
    "Service",
    "ServiceAttributes",
    "ServiceAttributesDict",
    "ServiceChange",
    "ServiceChangeDict",
    "ServiceDict",
    "ServiceFilter",
    "ServiceFilterDict",
    "ServiceNotFound",
    "ServiceNotFoundDict",
    "ServiceNotFoundError",
    "ServiceNotFoundErrorDict",
    "ServiceSummary",
    "ServiceSummaryDict",
    "Soa",
    "SoaChange",
    "SoaChangeDict",
    "SoaDict",
    "TagModel",
    "TagModelDict",
    "TagResourceRequest",
    "TagResourceRequestDict",
    "UntagResourceRequest",
    "UntagResourceRequestDict",
    "UpdateHttpNamespaceRequest",
    "UpdateHttpNamespaceRequestDict",
    "UpdateHttpNamespaceResponse",
    "UpdateHttpNamespaceResponseDict",
    "UpdateInstanceCustomHealthStatusRequest",
    "UpdateInstanceCustomHealthStatusRequestDict",
    "UpdatePrivateDnsNamespaceRequest",
    "UpdatePrivateDnsNamespaceRequestDict",
    "UpdatePrivateDnsNamespaceResponse",
    "UpdatePrivateDnsNamespaceResponseDict",
    "UpdatePublicDnsNamespaceRequest",
    "UpdatePublicDnsNamespaceRequestDict",
    "UpdatePublicDnsNamespaceResponse",
    "UpdatePublicDnsNamespaceResponseDict",
    "UpdateServiceAttributesRequest",
    "UpdateServiceAttributesRequestDict",
    "UpdateServiceRequest",
    "UpdateServiceRequestDict",
    "UpdateServiceResponse",
    "UpdateServiceResponseDict",
]
