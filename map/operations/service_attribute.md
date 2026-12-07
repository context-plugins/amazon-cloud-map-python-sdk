<!-- Generated file — do not edit; regenerated with the SDK. -->

# ServiceAttribute — operations

Accessor: `client.service_attribute` · Source: `amazon_cloud_map/apis/service_attribute.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.service_attribute.delete_service_attributes

- **Route**: `POST /#DeleteServiceAttributes`
- **Auth**: `sigv4`
- **Signature**: `def delete_service_attributes(x_amz_target: XAmzTargetAwsCloudMapServiceAttributeApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteServiceAttributesErrorBody]`
- **Error**: `DeleteServiceAttributesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsCloudMapServiceAttributeApiOrStr` | `amazon_cloud_map/models/enums/x_amz_target_aws_cloud_map_service_attribute_api.py` |
| `DeleteServiceAttributesErrorBody` | `amazon_cloud_map/errors/delete_service_attributes_error.py` |

### client.service_attribute.get_service_attributes

- **Route**: `POST /#GetServiceAttributes`
- **Auth**: `sigv4`
- **Signature**: `def get_service_attributes(x_amz_target: XAmzTargetGetServiceAttributesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetServiceAttributesErrorBody]`
- **Error**: `GetServiceAttributesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetServiceAttributesOrStr` | `amazon_cloud_map/models/enums/x_amz_target_get_service_attributes.py` |
| `GetServiceAttributesErrorBody` | `amazon_cloud_map/errors/get_service_attributes_error.py` |

### client.service_attribute.update_service_attributes

- **Route**: `POST /#UpdateServiceAttributes`
- **Auth**: `sigv4`
- **Signature**: `def update_service_attributes(x_amz_target: XAmzTargetUpdateServiceAttributesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateServiceAttributesErrorBody]`
- **Error**: `UpdateServiceAttributesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateServiceAttributesOrStr` | `amazon_cloud_map/models/enums/x_amz_target_update_service_attributes.py` |
| `UpdateServiceAttributesErrorBody` | `amazon_cloud_map/errors/update_service_attributes_error.py` |

