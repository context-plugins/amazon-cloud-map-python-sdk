<!-- Generated file — do not edit; regenerated with the SDK. -->

# Services — operations

Accessor: `client.services` · Source: `amazon_cloud_map/apis/services.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.services.create_service

- **Route**: `POST /#CreateService`
- **Auth**: `sigv4`
- **Signature**: `def create_service(x_amz_target: XAmzTargetAwsCloudMapServicesApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateServiceErrorBody]`
- **Error**: `CreateServiceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsCloudMapServicesApiOrStr` | `amazon_cloud_map/models/enums/x_amz_target_aws_cloud_map_services_api.py` |
| `CreateServiceErrorBody` | `amazon_cloud_map/errors/create_service_error.py` |

### client.services.delete_service

- **Route**: `POST /#DeleteService`
- **Auth**: `sigv4`
- **Signature**: `def delete_service(x_amz_target: XAmzTargetDeleteServiceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteServiceErrorBody]`
- **Error**: `DeleteServiceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteServiceOrStr` | `amazon_cloud_map/models/enums/x_amz_target_delete_service.py` |
| `DeleteServiceErrorBody` | `amazon_cloud_map/errors/delete_service_error.py` |

### client.services.get_service

- **Route**: `POST /#GetService`
- **Auth**: `sigv4`
- **Signature**: `def get_service(x_amz_target: XAmzTargetGetServiceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetServiceErrorBody]`
- **Error**: `GetServiceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetServiceOrStr` | `amazon_cloud_map/models/enums/x_amz_target_get_service.py` |
| `GetServiceErrorBody` | `amazon_cloud_map/errors/get_service_error.py` |

### client.services.list_services

- **Route**: `POST /#ListServices`
- **Auth**: `sigv4`
- **Signature**: `def list_services(x_amz_target: XAmzTargetListServicesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListServicesErrorBody]`
- **Error**: `ListServicesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListServicesOrStr` | `amazon_cloud_map/models/enums/x_amz_target_list_services.py` |
| `ListServicesErrorBody` | `amazon_cloud_map/errors/list_services_error.py` |

### client.services.update_service

- **Route**: `POST /#UpdateService`
- **Auth**: `sigv4`
- **Signature**: `def update_service(x_amz_target: XAmzTargetUpdateServiceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateServiceErrorBody]`
- **Error**: `UpdateServiceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateServiceOrStr` | `amazon_cloud_map/models/enums/x_amz_target_update_service.py` |
| `UpdateServiceErrorBody` | `amazon_cloud_map/errors/update_service_error.py` |

