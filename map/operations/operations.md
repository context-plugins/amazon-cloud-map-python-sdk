<!-- Generated file — do not edit; regenerated with the SDK. -->

# Operations — operations

Accessor: `client.operations` · Source: `amazon_cloud_map/apis/operations.py` · 15 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.operations.create_http_namespace

- **Route**: `POST /#CreateHttpNamespace`
- **Auth**: `sigv4`
- **Signature**: `def create_http_namespace(x_amz_target: XAmzTargetCreateHttpNamespaceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateHttpNamespaceErrorBody]`
- **Error**: `CreateHttpNamespaceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 409, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateHttpNamespaceOrStr` | `amazon_cloud_map/models/enums/x_amz_target_create_http_namespace.py` |
| `CreateHttpNamespaceErrorBody` | `amazon_cloud_map/errors/create_http_namespace_error.py` |

### client.operations.create_private_dns_namespace

- **Route**: `POST /#CreatePrivateDnsNamespace`
- **Auth**: `sigv4`
- **Signature**: `def create_private_dns_namespace(x_amz_target: XAmzTargetCreatePrivateDnsNamespaceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreatePrivateDnsNamespaceErrorBody]`
- **Error**: `CreatePrivateDnsNamespaceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 409, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreatePrivateDnsNamespaceOrStr` | `amazon_cloud_map/models/enums/x_amz_target_create_private_dns_namespace.py` |
| `CreatePrivateDnsNamespaceErrorBody` | `amazon_cloud_map/errors/create_private_dns_namespace_error.py` |

### client.operations.create_public_dns_namespace

- **Route**: `POST /#CreatePublicDnsNamespace`
- **Auth**: `sigv4`
- **Signature**: `def create_public_dns_namespace(x_amz_target: XAmzTargetCreatePublicDnsNamespaceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreatePublicDnsNamespaceErrorBody]`
- **Error**: `CreatePublicDnsNamespaceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 409, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreatePublicDnsNamespaceOrStr` | `amazon_cloud_map/models/enums/x_amz_target_create_public_dns_namespace.py` |
| `CreatePublicDnsNamespaceErrorBody` | `amazon_cloud_map/errors/create_public_dns_namespace_error.py` |

### client.operations.discover_instances2

- **Route**: `POST /#DiscoverInstances`
- **Auth**: `sigv4`
- **Signature**: `def discover_instances2(x_amz_target: XAmzTargetDiscoverInstancesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DiscoverInstances2ErrorBody]`
- **Error**: `DiscoverInstances2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 429, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDiscoverInstancesOrStr` | `amazon_cloud_map/models/enums/x_amz_target_discover_instances.py` |
| `DiscoverInstances2ErrorBody` | `amazon_cloud_map/errors/discover_instances2_error.py` |

### client.operations.discover_instances_revision

- **Route**: `POST /#DiscoverInstancesRevision`
- **Auth**: `sigv4`
- **Signature**: `def discover_instances_revision(x_amz_target: XAmzTargetDiscoverInstancesRevisionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DiscoverInstancesRevisionErrorBody]`
- **Error**: `DiscoverInstancesRevisionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 429, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDiscoverInstancesRevisionOrStr` | `amazon_cloud_map/models/enums/x_amz_target_discover_instances_revision.py` |
| `DiscoverInstancesRevisionErrorBody` | `amazon_cloud_map/errors/discover_instances_revision_error.py` |

### client.operations.get_instances_health_status

- **Route**: `POST /#GetInstancesHealthStatus`
- **Auth**: `sigv4`
- **Signature**: `def get_instances_health_status(x_amz_target: XAmzTargetGetInstancesHealthStatusOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetInstancesHealthStatusErrorBody]`
- **Error**: `GetInstancesHealthStatusErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetInstancesHealthStatusOrStr` | `amazon_cloud_map/models/enums/x_amz_target_get_instances_health_status.py` |
| `GetInstancesHealthStatusErrorBody` | `amazon_cloud_map/errors/get_instances_health_status_error.py` |

### client.operations.get_operation

- **Route**: `POST /#GetOperation`
- **Auth**: `sigv4`
- **Signature**: `def get_operation(x_amz_target: XAmzTargetGetOperationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetOperationErrorBody]`
- **Error**: `GetOperationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetOperationOrStr` | `amazon_cloud_map/models/enums/x_amz_target_get_operation.py` |
| `GetOperationErrorBody` | `amazon_cloud_map/errors/get_operation_error.py` |

### client.operations.list_operations

- **Route**: `POST /#ListOperations`
- **Auth**: `sigv4`
- **Signature**: `def list_operations(x_amz_target: XAmzTargetListOperationsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListOperationsErrorBody]`
- **Error**: `ListOperationsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListOperationsOrStr` | `amazon_cloud_map/models/enums/x_amz_target_list_operations.py` |
| `ListOperationsErrorBody` | `amazon_cloud_map/errors/list_operations_error.py` |

### client.operations.list_tags_for_resource

- **Route**: `POST /#ListTagsForResource`
- **Auth**: `sigv4`
- **Signature**: `def list_tags_for_resource(x_amz_target: XAmzTargetListTagsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListTagsForResourceErrorBody]`
- **Error**: `ListTagsForResourceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListTagsForResourceOrStr` | `amazon_cloud_map/models/enums/x_amz_target_list_tags_for_resource.py` |
| `ListTagsForResourceErrorBody` | `amazon_cloud_map/errors/list_tags_for_resource_error.py` |

### client.operations.tag_resource

- **Route**: `POST /#TagResource`
- **Auth**: `sigv4`
- **Signature**: `def tag_resource(x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, TagResourceErrorBody]`
- **Error**: `TagResourceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetTagResourceOrStr` | `amazon_cloud_map/models/enums/x_amz_target_tag_resource.py` |
| `TagResourceErrorBody` | `amazon_cloud_map/errors/tag_resource_error.py` |

### client.operations.untag_resource

- **Route**: `POST /#UntagResource`
- **Auth**: `sigv4`
- **Signature**: `def untag_resource(x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UntagResourceErrorBody]`
- **Error**: `UntagResourceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUntagResourceOrStr` | `amazon_cloud_map/models/enums/x_amz_target_untag_resource.py` |
| `UntagResourceErrorBody` | `amazon_cloud_map/errors/untag_resource_error.py` |

### client.operations.update_http_namespace

- **Route**: `POST /#UpdateHttpNamespace`
- **Auth**: `sigv4`
- **Signature**: `def update_http_namespace(x_amz_target: XAmzTargetUpdateHttpNamespaceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateHttpNamespaceErrorBody]`
- **Error**: `UpdateHttpNamespaceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateHttpNamespaceOrStr` | `amazon_cloud_map/models/enums/x_amz_target_update_http_namespace.py` |
| `UpdateHttpNamespaceErrorBody` | `amazon_cloud_map/errors/update_http_namespace_error.py` |

### client.operations.update_instance_custom_health_status

- **Route**: `POST /#UpdateInstanceCustomHealthStatus`
- **Auth**: `sigv4`
- **Signature**: `def update_instance_custom_health_status(x_amz_target: XAmzTargetUpdateInstanceCustomHealthStatusOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateInstanceCustomHealthStatusErrorBody]`
- **Error**: `UpdateInstanceCustomHealthStatusErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateInstanceCustomHealthStatusOrStr` | `amazon_cloud_map/models/enums/x_amz_target_update_instance_custom_health_status.py` |
| `UpdateInstanceCustomHealthStatusErrorBody` | `amazon_cloud_map/errors/update_instance_custom_health_status_error.py` |

### client.operations.update_private_dns_namespace

- **Route**: `POST /#UpdatePrivateDnsNamespace`
- **Auth**: `sigv4`
- **Signature**: `def update_private_dns_namespace(x_amz_target: XAmzTargetUpdatePrivateDnsNamespaceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdatePrivateDnsNamespaceErrorBody]`
- **Error**: `UpdatePrivateDnsNamespaceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdatePrivateDnsNamespaceOrStr` | `amazon_cloud_map/models/enums/x_amz_target_update_private_dns_namespace.py` |
| `UpdatePrivateDnsNamespaceErrorBody` | `amazon_cloud_map/errors/update_private_dns_namespace_error.py` |

### client.operations.update_public_dns_namespace

- **Route**: `POST /#UpdatePublicDnsNamespace`
- **Auth**: `sigv4`
- **Signature**: `def update_public_dns_namespace(x_amz_target: XAmzTargetUpdatePublicDnsNamespaceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdatePublicDnsNamespaceErrorBody]`
- **Error**: `UpdatePublicDnsNamespaceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdatePublicDnsNamespaceOrStr` | `amazon_cloud_map/models/enums/x_amz_target_update_public_dns_namespace.py` |
| `UpdatePublicDnsNamespaceErrorBody` | `amazon_cloud_map/errors/update_public_dns_namespace_error.py` |

