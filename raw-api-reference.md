# Raw Reference

**Raw** endpoints, reached through `with_raw_response`, return `ApiResult[T, E]` and never raise for an API error. For the parsed endpoints, see [API Reference](api-reference.md).

> Source: [AmazonCloudMapClient](amazon_cloud_map/client.py)

## Instances

> Source: [Instances](amazon_cloud_map/apis/instances.py)

<details>
<summary><code>def deregister_instance(x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeregisterInstanceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the Amazon Route 53 DNS records and health check, if any, that Cloud Map created for the specified instance.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.instances.with_raw_response.deregister_instance(
    XAmzTarget.ROUTE53_AUTO_NAMING_V20170314_DEREGISTER_INSTANCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeregisterInstanceErrorBody
```

**Async**

```python
result = await async_client.instances.with_raw_response.deregister_instance(
    XAmzTarget.ROUTE53_AUTO_NAMING_V20170314_DEREGISTER_INSTANCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeregisterInstanceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetOrStr](amazon_cloud_map/models/enums/x_amz_target.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_map/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloud_map/core/results.py)&#91;None, [DeregisterInstanceErrorBody](amazon_cloud_map/errors/deregister_instance_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeregisterInstanceErrorBody](amazon_cloud_map/errors/deregister_instance_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409 | <code>[RawError](amazon_cloud_map/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_map/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def discover_instances(x_amz_target: XAmzTargetDiscoverInstancesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DiscoverInstancesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Discovers registered instances for a specified namespace and service. You can use DiscoverInstances to discover instances for any type of namespace. DiscoverInstances returns a randomized list of instances allowing customers to distribute traffic evenly across instances. For public and private DNS namespaces, you can also use DNS queries to discover instances.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.instances.with_raw_response.discover_instances(
    XAmzTargetDiscoverInstances.ROUTE53_AUTO_NAMING_V20170314_DISCOVER_INSTANCES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DiscoverInstancesErrorBody
```

**Async**

```python
result = await async_client.instances.with_raw_response.discover_instances(
    XAmzTargetDiscoverInstances.ROUTE53_AUTO_NAMING_V20170314_DISCOVER_INSTANCES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DiscoverInstancesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDiscoverInstancesOrStr](amazon_cloud_map/models/enums/x_amz_target_discover_instances.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_map/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloud_map/core/results.py)&#91;None, [DiscoverInstancesErrorBody](amazon_cloud_map/errors/discover_instances_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DiscoverInstancesErrorBody](amazon_cloud_map/errors/discover_instances_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 429 | <code>[RawError](amazon_cloud_map/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_map/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_instance(x_amz_target: XAmzTargetGetInstanceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetInstanceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about a specified instance.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.instances.with_raw_response.get_instance(
    XAmzTargetGetInstance.ROUTE53_AUTO_NAMING_V20170314_GET_INSTANCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetInstanceErrorBody
```

**Async**

```python
result = await async_client.instances.with_raw_response.get_instance(
    XAmzTargetGetInstance.ROUTE53_AUTO_NAMING_V20170314_GET_INSTANCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetInstanceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetInstanceOrStr](amazon_cloud_map/models/enums/x_amz_target_get_instance.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_map/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloud_map/core/results.py)&#91;None, [GetInstanceErrorBody](amazon_cloud_map/errors/get_instance_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetInstanceErrorBody](amazon_cloud_map/errors/get_instance_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_cloud_map/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_map/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_instances(x_amz_target: XAmzTargetListInstancesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListInstancesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists summary information about the instances that you registered by using a specified service.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.instances.with_raw_response.list_instances(
    XAmzTargetListInstances.ROUTE53_AUTO_NAMING_V20170314_LIST_INSTANCES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListInstancesErrorBody
```

**Async**

```python
result = await async_client.instances.with_raw_response.list_instances(
    XAmzTargetListInstances.ROUTE53_AUTO_NAMING_V20170314_LIST_INSTANCES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListInstancesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListInstancesOrStr](amazon_cloud_map/models/enums/x_amz_target_list_instances.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_map/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloud_map/core/results.py)&#91;None, [ListInstancesErrorBody](amazon_cloud_map/errors/list_instances_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListInstancesErrorBody](amazon_cloud_map/errors/list_instances_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_cloud_map/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_map/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def register_instance(x_amz_target: XAmzTargetRegisterInstanceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RegisterInstanceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates or updates one or more records and, optionally, creates a health check based on the settings in a specified service. When you submit a RegisterInstance request, the following occurs: For each DNS record that you define in the service that's specified by ServiceId, a record is created or updated in the hosted zone that's associated with the corresponding namespace. If the service includes HealthCheckConfig, a health check is created based on the settings in the health check configuration. The health check, if any, is associated with each of the new or updated records. One RegisterInstance request must complete before you can submit another request and specify the same service ID and instance ID. For more information, see CreateService. When Cloud Map receives a DNS query for the specified DNS name, it returns the applicable value: If the health check is healthy: returns all the records If the health check is unhealthy: returns the applicable value for the last healthy instance If you didn't specify a health check configuration: returns all the records For the current quota on the number of instances that you can register using the same namespace and using the same service, s

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.instances.with_raw_response.register_instance(
    XAmzTargetRegisterInstance.ROUTE53_AUTO_NAMING_V20170314_REGISTER_INSTANCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RegisterInstanceErrorBody
```

**Async**

```python
result = await async_client.instances.with_raw_response.register_instance(
    XAmzTargetRegisterInstance.ROUTE53_AUTO_NAMING_V20170314_REGISTER_INSTANCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RegisterInstanceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetRegisterInstanceOrStr](amazon_cloud_map/models/enums/x_amz_target_register_instance.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_map/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloud_map/core/results.py)&#91;None, [RegisterInstanceErrorBody](amazon_cloud_map/errors/register_instance_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RegisterInstanceErrorBody](amazon_cloud_map/errors/register_instance_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409 | <code>[RawError](amazon_cloud_map/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_map/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Namespaces

> Source: [Namespaces](amazon_cloud_map/apis/namespaces.py)

<details>
<summary><code>def delete_namespace(x_amz_target: XAmzTargetAwsCloudMapNamespacesApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteNamespaceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a namespace from the current account. If the namespace still contains one or more services, the request fails.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.namespaces.with_raw_response.delete_namespace(
    XAmzTargetAwsCloudMapNamespacesApi.ROUTE53_AUTO_NAMING_V20170314_DELETE_NAMESPACE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteNamespaceErrorBody
```

**Async**

```python
result = await async_client.namespaces.with_raw_response.delete_namespace(
    XAmzTargetAwsCloudMapNamespacesApi.ROUTE53_AUTO_NAMING_V20170314_DELETE_NAMESPACE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteNamespaceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsCloudMapNamespacesApiOrStr](amazon_cloud_map/models/enums/x_amz_target_aws_cloud_map_namespaces_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_map/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloud_map/core/results.py)&#91;None, [DeleteNamespaceErrorBody](amazon_cloud_map/errors/delete_namespace_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteNamespaceErrorBody](amazon_cloud_map/errors/delete_namespace_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409 | <code>[RawError](amazon_cloud_map/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_map/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_namespace(x_amz_target: XAmzTargetGetNamespaceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetNamespaceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about a namespace.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.namespaces.with_raw_response.get_namespace(
    XAmzTargetGetNamespace.ROUTE53_AUTO_NAMING_V20170314_GET_NAMESPACE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetNamespaceErrorBody
```

**Async**

```python
result = await async_client.namespaces.with_raw_response.get_namespace(
    XAmzTargetGetNamespace.ROUTE53_AUTO_NAMING_V20170314_GET_NAMESPACE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetNamespaceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetNamespaceOrStr](amazon_cloud_map/models/enums/x_amz_target_get_namespace.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_map/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloud_map/core/results.py)&#91;None, [GetNamespaceErrorBody](amazon_cloud_map/errors/get_namespace_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetNamespaceErrorBody](amazon_cloud_map/errors/get_namespace_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_cloud_map/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_map/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_namespaces(x_amz_target: XAmzTargetListNamespacesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListNamespacesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists summary information about the namespaces that were created by the current Amazon Web Services account and shared with the current Amazon Web Services account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.namespaces.with_raw_response.list_namespaces(
    XAmzTargetListNamespaces.ROUTE53_AUTO_NAMING_V20170314_LIST_NAMESPACES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListNamespacesErrorBody
```

**Async**

```python
result = await async_client.namespaces.with_raw_response.list_namespaces(
    XAmzTargetListNamespaces.ROUTE53_AUTO_NAMING_V20170314_LIST_NAMESPACES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListNamespacesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListNamespacesOrStr](amazon_cloud_map/models/enums/x_amz_target_list_namespaces.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_map/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloud_map/core/results.py)&#91;None, [ListNamespacesErrorBody](amazon_cloud_map/errors/list_namespaces_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListNamespacesErrorBody](amazon_cloud_map/errors/list_namespaces_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_cloud_map/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_map/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Operations

> Source: [Operations](amazon_cloud_map/apis/operations.py)

<details>
<summary><code>def create_http_namespace(x_amz_target: XAmzTargetCreateHttpNamespaceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateHttpNamespaceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an HTTP namespace. Service instances registered using an HTTP namespace can be discovered using a DiscoverInstances request but can't be discovered using DNS. For the current quota on the number of namespaces that you can create using the same Amazon Web Services account, see Cloud Map quotas in the Cloud Map Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.create_http_namespace(
    XAmzTargetCreateHttpNamespace.ROUTE53_AUTO_NAMING_V20170314_CREATE_HTTP_NAMESPACE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateHttpNamespaceErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.create_http_namespace(
    XAmzTargetCreateHttpNamespace.ROUTE53_AUTO_NAMING_V20170314_CREATE_HTTP_NAMESPACE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateHttpNamespaceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateHttpNamespaceOrStr](amazon_cloud_map/models/enums/x_amz_target_create_http_namespace.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_map/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloud_map/core/results.py)&#91;None, [CreateHttpNamespaceErrorBody](amazon_cloud_map/errors/create_http_namespace_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateHttpNamespaceErrorBody](amazon_cloud_map/errors/create_http_namespace_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 409 | <code>[RawError](amazon_cloud_map/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_map/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_private_dns_namespace(x_amz_target: XAmzTargetCreatePrivateDnsNamespaceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreatePrivateDnsNamespaceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a private namespace based on DNS, which is visible only inside a specified Amazon VPC. The namespace defines your service naming scheme. For example, if you name your namespace example.com and name your service backend, the resulting DNS name for the service is backend.example.com. Service instances that are registered using a private DNS namespace can be discovered using either a DiscoverInstances request or using DNS. For the current quota on the number of namespaces that you can create using the same Amazon Web Services account, see Cloud Map quotas in the Cloud Map Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.create_private_dns_namespace(
    XAmzTargetCreatePrivateDnsNamespace.ROUTE53_AUTO_NAMING_V20170314_CREATE_PRIVATE_DNS_NAMESPACE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreatePrivateDnsNamespaceErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.create_private_dns_namespace(
    XAmzTargetCreatePrivateDnsNamespace.ROUTE53_AUTO_NAMING_V20170314_CREATE_PRIVATE_DNS_NAMESPACE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreatePrivateDnsNamespaceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreatePrivateDnsNamespaceOrStr](amazon_cloud_map/models/enums/x_amz_target_create_private_dns_namespace.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_map/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloud_map/core/results.py)&#91;None, [CreatePrivateDnsNamespaceErrorBody](amazon_cloud_map/errors/create_private_dns_namespace_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreatePrivateDnsNamespaceErrorBody](amazon_cloud_map/errors/create_private_dns_namespace_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 409 | <code>[RawError](amazon_cloud_map/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_map/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_public_dns_namespace(x_amz_target: XAmzTargetCreatePublicDnsNamespaceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreatePublicDnsNamespaceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a public namespace based on DNS, which is visible on the internet. The namespace defines your service naming scheme. For example, if you name your namespace example.com and name your service backend, the resulting DNS name for the service is backend.example.com. You can discover instances that were registered with a public DNS namespace by using either a DiscoverInstances request or using DNS. For the current quota on the number of namespaces that you can create using the same Amazon Web Services account, see Cloud Map quotas in the Cloud Map Developer Guide. The CreatePublicDnsNamespace API operation is not supported in the Amazon Web Services GovCloud (US) Regions.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.create_public_dns_namespace(
    XAmzTargetCreatePublicDnsNamespace.ROUTE53_AUTO_NAMING_V20170314_CREATE_PUBLIC_DNS_NAMESPACE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreatePublicDnsNamespaceErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.create_public_dns_namespace(
    XAmzTargetCreatePublicDnsNamespace.ROUTE53_AUTO_NAMING_V20170314_CREATE_PUBLIC_DNS_NAMESPACE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreatePublicDnsNamespaceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreatePublicDnsNamespaceOrStr](amazon_cloud_map/models/enums/x_amz_target_create_public_dns_namespace.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_map/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloud_map/core/results.py)&#91;None, [CreatePublicDnsNamespaceErrorBody](amazon_cloud_map/errors/create_public_dns_namespace_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreatePublicDnsNamespaceErrorBody](amazon_cloud_map/errors/create_public_dns_namespace_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 409 | <code>[RawError](amazon_cloud_map/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_map/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def discover_instances2(x_amz_target: XAmzTargetDiscoverInstancesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DiscoverInstances2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Discovers registered instances for a specified namespace and service. You can use DiscoverInstances to discover instances for any type of namespace. DiscoverInstances returns a randomized list of instances allowing customers to distribute traffic evenly across instances. For public and private DNS namespaces, you can also use DNS queries to discover instances.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.discover_instances2(
    XAmzTargetDiscoverInstances.ROUTE53_AUTO_NAMING_V20170314_DISCOVER_INSTANCES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DiscoverInstances2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.discover_instances2(
    XAmzTargetDiscoverInstances.ROUTE53_AUTO_NAMING_V20170314_DISCOVER_INSTANCES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DiscoverInstances2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDiscoverInstancesOrStr](amazon_cloud_map/models/enums/x_amz_target_discover_instances.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_map/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloud_map/core/results.py)&#91;None, [DiscoverInstances2ErrorBody](amazon_cloud_map/errors/discover_instances2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DiscoverInstances2ErrorBody](amazon_cloud_map/errors/discover_instances2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 429 | <code>[RawError](amazon_cloud_map/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_map/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def discover_instances_revision(x_amz_target: XAmzTargetDiscoverInstancesRevisionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DiscoverInstancesRevisionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Discovers the increasing revision associated with an instance.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.discover_instances_revision(
    XAmzTargetDiscoverInstancesRevision.ROUTE53_AUTO_NAMING_V20170314_DISCOVER_INSTANCES_REVISION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DiscoverInstancesRevisionErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.discover_instances_revision(
    XAmzTargetDiscoverInstancesRevision.ROUTE53_AUTO_NAMING_V20170314_DISCOVER_INSTANCES_REVISION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DiscoverInstancesRevisionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDiscoverInstancesRevisionOrStr](amazon_cloud_map/models/enums/x_amz_target_discover_instances_revision.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_map/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloud_map/core/results.py)&#91;None, [DiscoverInstancesRevisionErrorBody](amazon_cloud_map/errors/discover_instances_revision_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DiscoverInstancesRevisionErrorBody](amazon_cloud_map/errors/discover_instances_revision_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 429 | <code>[RawError](amazon_cloud_map/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_map/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_instances_health_status(x_amz_target: XAmzTargetGetInstancesHealthStatusOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetInstancesHealthStatusErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets the current health status (Healthy, Unhealthy, or Unknown) of one or more instances that are associated with a specified service. There's a brief delay between when you register an instance and when the health status for the instance is available.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_instances_health_status(
    XAmzTargetGetInstancesHealthStatus.ROUTE53_AUTO_NAMING_V20170314_GET_INSTANCES_HEALTH_STATUS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetInstancesHealthStatusErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_instances_health_status(
    XAmzTargetGetInstancesHealthStatus.ROUTE53_AUTO_NAMING_V20170314_GET_INSTANCES_HEALTH_STATUS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetInstancesHealthStatusErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetInstancesHealthStatusOrStr](amazon_cloud_map/models/enums/x_amz_target_get_instances_health_status.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_map/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloud_map/core/results.py)&#91;None, [GetInstancesHealthStatusErrorBody](amazon_cloud_map/errors/get_instances_health_status_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetInstancesHealthStatusErrorBody](amazon_cloud_map/errors/get_instances_health_status_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_cloud_map/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_map/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_operation(x_amz_target: XAmzTargetGetOperationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetOperationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about any operation that returns an operation ID in the response, such as a CreateHttpNamespace request. To get a list of operations that match specified criteria, see ListOperations.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_operation(
    XAmzTargetGetOperation.ROUTE53_AUTO_NAMING_V20170314_GET_OPERATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetOperationErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_operation(
    XAmzTargetGetOperation.ROUTE53_AUTO_NAMING_V20170314_GET_OPERATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetOperationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetOperationOrStr](amazon_cloud_map/models/enums/x_amz_target_get_operation.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_map/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloud_map/core/results.py)&#91;None, [GetOperationErrorBody](amazon_cloud_map/errors/get_operation_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetOperationErrorBody](amazon_cloud_map/errors/get_operation_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_cloud_map/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_map/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_operations(x_amz_target: XAmzTargetListOperationsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListOperationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists operations that match the criteria that you specify.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_operations(
    XAmzTargetListOperations.ROUTE53_AUTO_NAMING_V20170314_LIST_OPERATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListOperationsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_operations(
    XAmzTargetListOperations.ROUTE53_AUTO_NAMING_V20170314_LIST_OPERATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListOperationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListOperationsOrStr](amazon_cloud_map/models/enums/x_amz_target_list_operations.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_map/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloud_map/core/results.py)&#91;None, [ListOperationsErrorBody](amazon_cloud_map/errors/list_operations_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListOperationsErrorBody](amazon_cloud_map/errors/list_operations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_cloud_map/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_map/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_tags_for_resource(x_amz_target: XAmzTargetListTagsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListTagsForResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists tags for the specified resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_tags_for_resource(
    XAmzTargetListTagsForResource.ROUTE53_AUTO_NAMING_V20170314_LIST_TAGS_FOR_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResourceErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_tags_for_resource(
    XAmzTargetListTagsForResource.ROUTE53_AUTO_NAMING_V20170314_LIST_TAGS_FOR_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListTagsForResourceOrStr](amazon_cloud_map/models/enums/x_amz_target_list_tags_for_resource.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_map/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloud_map/core/results.py)&#91;None, [ListTagsForResourceErrorBody](amazon_cloud_map/errors/list_tags_for_resource_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListTagsForResourceErrorBody](amazon_cloud_map/errors/list_tags_for_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_cloud_map/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_map/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def tag_resource(x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, TagResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds one or more tags to the specified resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.tag_resource(
    XAmzTargetTagResource.ROUTE53_AUTO_NAMING_V20170314_TAG_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResourceErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.tag_resource(
    XAmzTargetTagResource.ROUTE53_AUTO_NAMING_V20170314_TAG_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetTagResourceOrStr](amazon_cloud_map/models/enums/x_amz_target_tag_resource.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_map/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloud_map/core/results.py)&#91;None, [TagResourceErrorBody](amazon_cloud_map/errors/tag_resource_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[TagResourceErrorBody](amazon_cloud_map/errors/tag_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_cloud_map/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_map/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def untag_resource(x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UntagResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes one or more tags from the specified resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.untag_resource(
    XAmzTargetUntagResource.ROUTE53_AUTO_NAMING_V20170314_UNTAG_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResourceErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.untag_resource(
    XAmzTargetUntagResource.ROUTE53_AUTO_NAMING_V20170314_UNTAG_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUntagResourceOrStr](amazon_cloud_map/models/enums/x_amz_target_untag_resource.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_map/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloud_map/core/results.py)&#91;None, [UntagResourceErrorBody](amazon_cloud_map/errors/untag_resource_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UntagResourceErrorBody](amazon_cloud_map/errors/untag_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_cloud_map/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_map/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_http_namespace(x_amz_target: XAmzTargetUpdateHttpNamespaceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateHttpNamespaceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates an HTTP namespace.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.update_http_namespace(
    XAmzTargetUpdateHttpNamespace.ROUTE53_AUTO_NAMING_V20170314_UPDATE_HTTP_NAMESPACE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateHttpNamespaceErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.update_http_namespace(
    XAmzTargetUpdateHttpNamespace.ROUTE53_AUTO_NAMING_V20170314_UPDATE_HTTP_NAMESPACE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateHttpNamespaceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateHttpNamespaceOrStr](amazon_cloud_map/models/enums/x_amz_target_update_http_namespace.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_map/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloud_map/core/results.py)&#91;None, [UpdateHttpNamespaceErrorBody](amazon_cloud_map/errors/update_http_namespace_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateHttpNamespaceErrorBody](amazon_cloud_map/errors/update_http_namespace_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409 | <code>[RawError](amazon_cloud_map/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_map/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_instance_custom_health_status(x_amz_target: XAmzTargetUpdateInstanceCustomHealthStatusOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateInstanceCustomHealthStatusErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Submits a request to change the health status of a custom health check to healthy or unhealthy. You can use UpdateInstanceCustomHealthStatus to change the status only for custom health checks, which you define using HealthCheckCustomConfig when you create a service. You can't use it to change the status for Route 53 health checks, which you define using HealthCheckConfig. For more information, see HealthCheckCustomConfig.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.update_instance_custom_health_status(
    XAmzTargetUpdateInstanceCustomHealthStatus.ROUTE53_AUTO_NAMING_V20170314_UPDATE_INSTANCE_CUSTOM_HEALTH_STATUS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateInstanceCustomHealthStatusErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.update_instance_custom_health_status(
    XAmzTargetUpdateInstanceCustomHealthStatus.ROUTE53_AUTO_NAMING_V20170314_UPDATE_INSTANCE_CUSTOM_HEALTH_STATUS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateInstanceCustomHealthStatusErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateInstanceCustomHealthStatusOrStr](amazon_cloud_map/models/enums/x_amz_target_update_instance_custom_health_status.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_map/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloud_map/core/results.py)&#91;None, [UpdateInstanceCustomHealthStatusErrorBody](amazon_cloud_map/errors/update_instance_custom_health_status_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateInstanceCustomHealthStatusErrorBody](amazon_cloud_map/errors/update_instance_custom_health_status_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_cloud_map/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_map/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_private_dns_namespace(x_amz_target: XAmzTargetUpdatePrivateDnsNamespaceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdatePrivateDnsNamespaceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a private DNS namespace.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.update_private_dns_namespace(
    XAmzTargetUpdatePrivateDnsNamespace.ROUTE53_AUTO_NAMING_V20170314_UPDATE_PRIVATE_DNS_NAMESPACE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdatePrivateDnsNamespaceErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.update_private_dns_namespace(
    XAmzTargetUpdatePrivateDnsNamespace.ROUTE53_AUTO_NAMING_V20170314_UPDATE_PRIVATE_DNS_NAMESPACE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdatePrivateDnsNamespaceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdatePrivateDnsNamespaceOrStr](amazon_cloud_map/models/enums/x_amz_target_update_private_dns_namespace.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_map/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloud_map/core/results.py)&#91;None, [UpdatePrivateDnsNamespaceErrorBody](amazon_cloud_map/errors/update_private_dns_namespace_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdatePrivateDnsNamespaceErrorBody](amazon_cloud_map/errors/update_private_dns_namespace_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409 | <code>[RawError](amazon_cloud_map/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_map/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_public_dns_namespace(x_amz_target: XAmzTargetUpdatePublicDnsNamespaceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdatePublicDnsNamespaceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a public DNS namespace.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.update_public_dns_namespace(
    XAmzTargetUpdatePublicDnsNamespace.ROUTE53_AUTO_NAMING_V20170314_UPDATE_PUBLIC_DNS_NAMESPACE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdatePublicDnsNamespaceErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.update_public_dns_namespace(
    XAmzTargetUpdatePublicDnsNamespace.ROUTE53_AUTO_NAMING_V20170314_UPDATE_PUBLIC_DNS_NAMESPACE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdatePublicDnsNamespaceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdatePublicDnsNamespaceOrStr](amazon_cloud_map/models/enums/x_amz_target_update_public_dns_namespace.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_map/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloud_map/core/results.py)&#91;None, [UpdatePublicDnsNamespaceErrorBody](amazon_cloud_map/errors/update_public_dns_namespace_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdatePublicDnsNamespaceErrorBody](amazon_cloud_map/errors/update_public_dns_namespace_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409 | <code>[RawError](amazon_cloud_map/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_map/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## ServiceAttribute

> Source: [ServiceAttribute](amazon_cloud_map/apis/service_attribute.py)

<details>
<summary><code>def delete_service_attributes(x_amz_target: XAmzTargetAwsCloudMapServiceAttributeApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteServiceAttributesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes specific attributes associated with a service.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.service_attribute.with_raw_response.delete_service_attributes(
    XAmzTargetAwsCloudMapServiceAttributeApi.ROUTE53_AUTO_NAMING_V20170314_DELETE_SERVICE_ATTRIBUTES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteServiceAttributesErrorBody
```

**Async**

```python
result = await async_client.service_attribute.with_raw_response.delete_service_attributes(
    XAmzTargetAwsCloudMapServiceAttributeApi.ROUTE53_AUTO_NAMING_V20170314_DELETE_SERVICE_ATTRIBUTES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteServiceAttributesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsCloudMapServiceAttributeApiOrStr](amazon_cloud_map/models/enums/x_amz_target_aws_cloud_map_service_attribute_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_map/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloud_map/core/results.py)&#91;None, [DeleteServiceAttributesErrorBody](amazon_cloud_map/errors/delete_service_attributes_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteServiceAttributesErrorBody](amazon_cloud_map/errors/delete_service_attributes_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_cloud_map/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_map/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_service_attributes(x_amz_target: XAmzTargetGetServiceAttributesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetServiceAttributesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the attributes associated with a specified service.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.service_attribute.with_raw_response.get_service_attributes(
    XAmzTargetGetServiceAttributes.ROUTE53_AUTO_NAMING_V20170314_GET_SERVICE_ATTRIBUTES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetServiceAttributesErrorBody
```

**Async**

```python
result = await async_client.service_attribute.with_raw_response.get_service_attributes(
    XAmzTargetGetServiceAttributes.ROUTE53_AUTO_NAMING_V20170314_GET_SERVICE_ATTRIBUTES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetServiceAttributesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetServiceAttributesOrStr](amazon_cloud_map/models/enums/x_amz_target_get_service_attributes.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_map/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloud_map/core/results.py)&#91;None, [GetServiceAttributesErrorBody](amazon_cloud_map/errors/get_service_attributes_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetServiceAttributesErrorBody](amazon_cloud_map/errors/get_service_attributes_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_cloud_map/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_map/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_service_attributes(x_amz_target: XAmzTargetUpdateServiceAttributesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateServiceAttributesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Submits a request to update a specified service to add service-level attributes.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.service_attribute.with_raw_response.update_service_attributes(
    XAmzTargetUpdateServiceAttributes.ROUTE53_AUTO_NAMING_V20170314_UPDATE_SERVICE_ATTRIBUTES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateServiceAttributesErrorBody
```

**Async**

```python
result = await async_client.service_attribute.with_raw_response.update_service_attributes(
    XAmzTargetUpdateServiceAttributes.ROUTE53_AUTO_NAMING_V20170314_UPDATE_SERVICE_ATTRIBUTES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateServiceAttributesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateServiceAttributesOrStr](amazon_cloud_map/models/enums/x_amz_target_update_service_attributes.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_map/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloud_map/core/results.py)&#91;None, [UpdateServiceAttributesErrorBody](amazon_cloud_map/errors/update_service_attributes_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateServiceAttributesErrorBody](amazon_cloud_map/errors/update_service_attributes_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_cloud_map/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_map/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Services

> Source: [Services](amazon_cloud_map/apis/services.py)

<details>
<summary><code>def create_service(x_amz_target: XAmzTargetAwsCloudMapServicesApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateServiceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a service. This action defines the configuration for the following entities: For public and private DNS namespaces, one of the following combinations of DNS records in Amazon Route 53: A AAAA A and AAAA SRV CNAME Optionally, a health check After you create the service, you can submit a RegisterInstance request, and Cloud Map uses the values in the configuration to create the specified entities. For the current quota on the number of instances that you can register using the same namespace and using the same service, see Cloud Map quotas in the Cloud Map Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.services.with_raw_response.create_service(
    XAmzTargetAwsCloudMapServicesApi.ROUTE53_AUTO_NAMING_V20170314_CREATE_SERVICE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateServiceErrorBody
```

**Async**

```python
result = await async_client.services.with_raw_response.create_service(
    XAmzTargetAwsCloudMapServicesApi.ROUTE53_AUTO_NAMING_V20170314_CREATE_SERVICE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateServiceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsCloudMapServicesApiOrStr](amazon_cloud_map/models/enums/x_amz_target_aws_cloud_map_services_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_map/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloud_map/core/results.py)&#91;None, [CreateServiceErrorBody](amazon_cloud_map/errors/create_service_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateServiceErrorBody](amazon_cloud_map/errors/create_service_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_cloud_map/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_map/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_service(x_amz_target: XAmzTargetDeleteServiceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteServiceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a specified service and all associated service attributes. If the service still contains one or more registered instances, the request fails.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.services.with_raw_response.delete_service(
    XAmzTargetDeleteService.ROUTE53_AUTO_NAMING_V20170314_DELETE_SERVICE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteServiceErrorBody
```

**Async**

```python
result = await async_client.services.with_raw_response.delete_service(
    XAmzTargetDeleteService.ROUTE53_AUTO_NAMING_V20170314_DELETE_SERVICE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteServiceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteServiceOrStr](amazon_cloud_map/models/enums/x_amz_target_delete_service.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_map/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloud_map/core/results.py)&#91;None, [DeleteServiceErrorBody](amazon_cloud_map/errors/delete_service_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteServiceErrorBody](amazon_cloud_map/errors/delete_service_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409 | <code>[RawError](amazon_cloud_map/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_map/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_service(x_amz_target: XAmzTargetGetServiceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetServiceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets the settings for a specified service.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.services.with_raw_response.get_service(XAmzTargetGetService.ROUTE53_AUTO_NAMING_V20170314_GET_SERVICE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetServiceErrorBody
```

**Async**

```python
result = await async_client.services.with_raw_response.get_service(
    XAmzTargetGetService.ROUTE53_AUTO_NAMING_V20170314_GET_SERVICE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetServiceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetServiceOrStr](amazon_cloud_map/models/enums/x_amz_target_get_service.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_map/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloud_map/core/results.py)&#91;None, [GetServiceErrorBody](amazon_cloud_map/errors/get_service_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetServiceErrorBody](amazon_cloud_map/errors/get_service_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_cloud_map/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_map/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_services(x_amz_target: XAmzTargetListServicesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListServicesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists summary information for all the services that are associated with one or more namespaces.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.services.with_raw_response.list_services(
    XAmzTargetListServices.ROUTE53_AUTO_NAMING_V20170314_LIST_SERVICES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListServicesErrorBody
```

**Async**

```python
result = await async_client.services.with_raw_response.list_services(
    XAmzTargetListServices.ROUTE53_AUTO_NAMING_V20170314_LIST_SERVICES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListServicesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListServicesOrStr](amazon_cloud_map/models/enums/x_amz_target_list_services.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_map/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloud_map/core/results.py)&#91;None, [ListServicesErrorBody](amazon_cloud_map/errors/list_services_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListServicesErrorBody](amazon_cloud_map/errors/list_services_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_cloud_map/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_map/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_service(x_amz_target: XAmzTargetUpdateServiceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateServiceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Submits a request to perform the following operations: Update the TTL setting for existing DnsRecords configurations Add, update, or delete HealthCheckConfig for a specified service You can't add, update, or delete a HealthCheckCustomConfig configuration. For public and private DNS namespaces, note the following: If you omit any existing DnsRecords or HealthCheckConfig configurations from an UpdateService request, the configurations are deleted from the service. If you omit an existing HealthCheckCustomConfig configuration from an UpdateService request, the configuration isn't deleted from the service. You can't call UpdateService and update settings in the following scenarios: When the service is associated with an HTTP namespace When the service is associated with a shared namespace and contains instances that were registered by Amazon Web Services accounts other than the account making the UpdateService call When you update settings for a service, Cloud Map also updates the corresponding settings in all the records and health checks that were created by using the specified service.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.services.with_raw_response.update_service(
    XAmzTargetUpdateService.ROUTE53_AUTO_NAMING_V20170314_UPDATE_SERVICE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateServiceErrorBody
```

**Async**

```python
result = await async_client.services.with_raw_response.update_service(
    XAmzTargetUpdateService.ROUTE53_AUTO_NAMING_V20170314_UPDATE_SERVICE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateServiceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateServiceOrStr](amazon_cloud_map/models/enums/x_amz_target_update_service.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud_map/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloud_map/core/results.py)&#91;None, [UpdateServiceErrorBody](amazon_cloud_map/errors/update_service_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateServiceErrorBody](amazon_cloud_map/errors/update_service_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409 | <code>[RawError](amazon_cloud_map/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud_map/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

