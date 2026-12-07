<!-- Generated file — do not edit; regenerated with the SDK. -->

# Instances — operations

Accessor: `client.instances` · Source: `amazon_cloud_map/apis/instances.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.instances.deregister_instance

- **Route**: `POST /#DeregisterInstance`
- **Auth**: `sigv4`
- **Signature**: `def deregister_instance(x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeregisterInstanceErrorBody]`
- **Error**: `DeregisterInstanceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetOrStr` | `amazon_cloud_map/models/enums/x_amz_target.py` |
| `DeregisterInstanceErrorBody` | `amazon_cloud_map/errors/deregister_instance_error.py` |

### client.instances.discover_instances

- **Route**: `POST /#DiscoverInstances`
- **Auth**: `sigv4`
- **Signature**: `def discover_instances(x_amz_target: XAmzTargetDiscoverInstancesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DiscoverInstancesErrorBody]`
- **Error**: `DiscoverInstancesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 429, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDiscoverInstancesOrStr` | `amazon_cloud_map/models/enums/x_amz_target_discover_instances.py` |
| `DiscoverInstancesErrorBody` | `amazon_cloud_map/errors/discover_instances_error.py` |

### client.instances.get_instance

- **Route**: `POST /#GetInstance`
- **Auth**: `sigv4`
- **Signature**: `def get_instance(x_amz_target: XAmzTargetGetInstanceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetInstanceErrorBody]`
- **Error**: `GetInstanceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetInstanceOrStr` | `amazon_cloud_map/models/enums/x_amz_target_get_instance.py` |
| `GetInstanceErrorBody` | `amazon_cloud_map/errors/get_instance_error.py` |

### client.instances.list_instances

- **Route**: `POST /#ListInstances`
- **Auth**: `sigv4`
- **Signature**: `def list_instances(x_amz_target: XAmzTargetListInstancesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListInstancesErrorBody]`
- **Error**: `ListInstancesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListInstancesOrStr` | `amazon_cloud_map/models/enums/x_amz_target_list_instances.py` |
| `ListInstancesErrorBody` | `amazon_cloud_map/errors/list_instances_error.py` |

### client.instances.register_instance

- **Route**: `POST /#RegisterInstance`
- **Auth**: `sigv4`
- **Signature**: `def register_instance(x_amz_target: XAmzTargetRegisterInstanceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RegisterInstanceErrorBody]`
- **Error**: `RegisterInstanceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetRegisterInstanceOrStr` | `amazon_cloud_map/models/enums/x_amz_target_register_instance.py` |
| `RegisterInstanceErrorBody` | `amazon_cloud_map/errors/register_instance_error.py` |

