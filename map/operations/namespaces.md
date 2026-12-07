<!-- Generated file — do not edit; regenerated with the SDK. -->

# Namespaces — operations

Accessor: `client.namespaces` · Source: `amazon_cloud_map/apis/namespaces.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.namespaces.delete_namespace

- **Route**: `POST /#DeleteNamespace`
- **Auth**: `sigv4`
- **Signature**: `def delete_namespace(x_amz_target: XAmzTargetAwsCloudMapNamespacesApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteNamespaceErrorBody]`
- **Error**: `DeleteNamespaceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsCloudMapNamespacesApiOrStr` | `amazon_cloud_map/models/enums/x_amz_target_aws_cloud_map_namespaces_api.py` |
| `DeleteNamespaceErrorBody` | `amazon_cloud_map/errors/delete_namespace_error.py` |

### client.namespaces.get_namespace

- **Route**: `POST /#GetNamespace`
- **Auth**: `sigv4`
- **Signature**: `def get_namespace(x_amz_target: XAmzTargetGetNamespaceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetNamespaceErrorBody]`
- **Error**: `GetNamespaceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetNamespaceOrStr` | `amazon_cloud_map/models/enums/x_amz_target_get_namespace.py` |
| `GetNamespaceErrorBody` | `amazon_cloud_map/errors/get_namespace_error.py` |

### client.namespaces.list_namespaces

- **Route**: `POST /#ListNamespaces`
- **Auth**: `sigv4`
- **Signature**: `def list_namespaces(x_amz_target: XAmzTargetListNamespacesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListNamespacesErrorBody]`
- **Error**: `ListNamespacesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListNamespacesOrStr` | `amazon_cloud_map/models/enums/x_amz_target_list_namespaces.py` |
| `ListNamespacesErrorBody` | `amazon_cloud_map/errors/list_namespaces_error.py` |

