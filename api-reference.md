# Reference

**Parsed** endpoints return the typed payload and raise `ApiError` on a documented non-2xx. For the raw endpoints, see [Raw API Reference](raw-api-reference.md).

> Source: [AmazonEntityResolutionClient](amazon_entity_resolution/client.py)

## Idmappingworkflows

> Source: [Idmappingworkflows](amazon_entity_resolution/apis/idmappingworkflows.py)

<details>
<summary><code>def create_id_mapping_workflow(*, body: IdmappingworkflowsRequest | IdmappingworkflowsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateIdMappingWorkflowOutput</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an IdMappingWorkflow object which stores the configuration of the data processing job to be run. Each IdMappingWorkflow must have a unique workflow name. To modify an existing workflow, use the UpdateIdMappingWorkflow API. Incremental processing is not supported for ID mapping workflows.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.idmappingworkflows.create_id_mapping_workflow()
    # TODO: Handle 'response' of type CreateIdMappingWorkflowOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateIdMappingWorkflowErrorBody
```

**Async**

```python
try:
    response = await async_client.idmappingworkflows.create_id_mapping_workflow()
    # TODO: Handle 'response' of type CreateIdMappingWorkflowOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateIdMappingWorkflowErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[IdmappingworkflowsRequest](amazon_entity_resolution/models/idmappingworkflows_request.py) \| [IdmappingworkflowsRequestDict](amazon_entity_resolution/models/idmappingworkflows_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_entity_resolution/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[CreateIdMappingWorkflowOutput](amazon_entity_resolution/models/create_id_mapping_workflow_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_entity_resolution/core/exceptions.py)&#91;[CreateIdMappingWorkflowErrorBody](amazon_entity_resolution/errors/create_id_mapping_workflow_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ConflictException](amazon_entity_resolution/models/conflict_exception.py)</code> |
| 402 | <code>[ExceedsLimitException](amazon_entity_resolution/models/exceeds_limit_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_entity_resolution/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_entity_resolution/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_entity_resolution/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_entity_resolution/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_id_mapping_workflow(workflow_name: str, *, request_options: RequestOptionsOrDict | None = None) -> DeleteIdMappingWorkflowOutput</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the IdMappingWorkflow with a given name. This operation returns a ResourceNotFoundException if a workflow with the given name does not exist.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.idmappingworkflows.delete_id_mapping_workflow("some example string")
    # TODO: Handle 'response' of type DeleteIdMappingWorkflowOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteIdMappingWorkflowErrorBody
```

**Async**

```python
try:
    response = await async_client.idmappingworkflows.delete_id_mapping_workflow("some example string")
    # TODO: Handle 'response' of type DeleteIdMappingWorkflowOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteIdMappingWorkflowErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>workflow_name</code> | <code>str</code> | The name of the workflow to be deleted. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_entity_resolution/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[DeleteIdMappingWorkflowOutput](amazon_entity_resolution/models/delete_id_mapping_workflow_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_entity_resolution/core/exceptions.py)&#91;[DeleteIdMappingWorkflowErrorBody](amazon_entity_resolution/errors/delete_id_mapping_workflow_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ConflictException](amazon_entity_resolution/models/conflict_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_entity_resolution/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_entity_resolution/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_entity_resolution/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_entity_resolution/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_entity_resolution/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_id_mapping_workflow(workflow_name: str, *, request_options: RequestOptionsOrDict | None = None) -> GetIdMappingWorkflowOutput</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the IdMappingWorkflow with a given name, if it exists.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.idmappingworkflows.get_id_mapping_workflow("some example string")
    # TODO: Handle 'response' of type GetIdMappingWorkflowOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetIdMappingWorkflowErrorBody
```

**Async**

```python
try:
    response = await async_client.idmappingworkflows.get_id_mapping_workflow("some example string")
    # TODO: Handle 'response' of type GetIdMappingWorkflowOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetIdMappingWorkflowErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>workflow_name</code> | <code>str</code> | The name of the workflow. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_entity_resolution/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetIdMappingWorkflowOutput](amazon_entity_resolution/models/get_id_mapping_workflow_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_entity_resolution/core/exceptions.py)&#91;[GetIdMappingWorkflowErrorBody](amazon_entity_resolution/errors/get_id_mapping_workflow_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_entity_resolution/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_entity_resolution/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_entity_resolution/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_entity_resolution/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_entity_resolution/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_entity_resolution/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_id_mapping_workflows(*, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ListIdMappingWorkflowsOutput</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of all the IdMappingWorkflows that have been created for an Amazon Web Services account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.idmappingworkflows.list_id_mapping_workflows()
    # TODO: Handle 'response' of type ListIdMappingWorkflowsOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListIdMappingWorkflowsErrorBody
```

**Async**

```python
try:
    response = await async_client.idmappingworkflows.list_id_mapping_workflows()
    # TODO: Handle 'response' of type ListIdMappingWorkflowsOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListIdMappingWorkflowsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>next_token</code> | <code>str \| None</code> | The pagination token from the previous API call.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of objects returned per page.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_entity_resolution/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListIdMappingWorkflowsOutput](amazon_entity_resolution/models/list_id_mapping_workflows_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_entity_resolution/core/exceptions.py)&#91;[ListIdMappingWorkflowsErrorBody](amazon_entity_resolution/errors/list_id_mapping_workflows_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_entity_resolution/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_entity_resolution/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_entity_resolution/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_entity_resolution/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_entity_resolution/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_id_mapping_workflow(workflow_name: str, *, body: IdmappingworkflowsRequestUpdateIdMappingWorkflow | IdmappingworkflowsRequestUpdateIdMappingWorkflowDict | None = None, request_options: RequestOptionsOrDict | None = None) -> UpdateIdMappingWorkflowOutput</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates an existing IdMappingWorkflow. This method is identical to CreateIdMappingWorkflow, except it uses an HTTP PUT request instead of a POST request, and the IdMappingWorkflow must already exist for the method to succeed. Incremental processing is not supported for ID mapping workflows.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.idmappingworkflows.update_id_mapping_workflow("some example string")
    # TODO: Handle 'response' of type UpdateIdMappingWorkflowOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateIdMappingWorkflowErrorBody
```

**Async**

```python
try:
    response = await async_client.idmappingworkflows.update_id_mapping_workflow("some example string")
    # TODO: Handle 'response' of type UpdateIdMappingWorkflowOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateIdMappingWorkflowErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>workflow_name</code> | <code>str</code> | The name of the workflow. |
| <code>body</code> | <code>[IdmappingworkflowsRequestUpdateIdMappingWorkflow](amazon_entity_resolution/models/idmappingworkflows_request_update_id_mapping_workflow.py) \| [IdmappingworkflowsRequestUpdateIdMappingWorkflowDict](amazon_entity_resolution/models/idmappingworkflows_request_update_id_mapping_workflow.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_entity_resolution/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[UpdateIdMappingWorkflowOutput](amazon_entity_resolution/models/update_id_mapping_workflow_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_entity_resolution/core/exceptions.py)&#91;[UpdateIdMappingWorkflowErrorBody](amazon_entity_resolution/errors/update_id_mapping_workflow_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_entity_resolution/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_entity_resolution/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_entity_resolution/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_entity_resolution/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_entity_resolution/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_entity_resolution/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Idnamespaces

> Source: [Idnamespaces](amazon_entity_resolution/apis/idnamespaces.py)

<details>
<summary><code>def create_id_namespace(*, body: IdnamespacesRequest | IdnamespacesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateIdNamespaceOutput</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an ID namespace object which will help customers provide metadata explaining their dataset and how to use it. Each ID namespace must have a unique name. To modify an existing ID namespace, use the UpdateIdNamespace API.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.idnamespaces.create_id_namespace()
    # TODO: Handle 'response' of type CreateIdNamespaceOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateIdNamespaceErrorBody
```

**Async**

```python
try:
    response = await async_client.idnamespaces.create_id_namespace()
    # TODO: Handle 'response' of type CreateIdNamespaceOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateIdNamespaceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[IdnamespacesRequest](amazon_entity_resolution/models/idnamespaces_request.py) \| [IdnamespacesRequestDict](amazon_entity_resolution/models/idnamespaces_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_entity_resolution/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[CreateIdNamespaceOutput](amazon_entity_resolution/models/create_id_namespace_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_entity_resolution/core/exceptions.py)&#91;[CreateIdNamespaceErrorBody](amazon_entity_resolution/errors/create_id_namespace_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ConflictException](amazon_entity_resolution/models/conflict_exception.py)</code> |
| 402 | <code>[ExceedsLimitException](amazon_entity_resolution/models/exceeds_limit_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_entity_resolution/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_entity_resolution/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_entity_resolution/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_entity_resolution/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_id_namespace(id_namespace_name: str, *, request_options: RequestOptionsOrDict | None = None) -> DeleteIdNamespaceOutput</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the IdNamespace with a given name. This operation returns a ResourceNotFoundException if an ID namespace with the given name does not exist.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.idnamespaces.delete_id_namespace("some example string")
    # TODO: Handle 'response' of type DeleteIdNamespaceOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteIdNamespaceErrorBody
```

**Async**

```python
try:
    response = await async_client.idnamespaces.delete_id_namespace("some example string")
    # TODO: Handle 'response' of type DeleteIdNamespaceOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteIdNamespaceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_namespace_name</code> | <code>str</code> | The name of the ID namespace. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_entity_resolution/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[DeleteIdNamespaceOutput](amazon_entity_resolution/models/delete_id_namespace_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_entity_resolution/core/exceptions.py)&#91;[DeleteIdNamespaceErrorBody](amazon_entity_resolution/errors/delete_id_namespace_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_entity_resolution/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_entity_resolution/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_entity_resolution/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_entity_resolution/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_entity_resolution/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_entity_resolution/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_id_namespace(id_namespace_name: str, *, request_options: RequestOptionsOrDict | None = None) -> GetIdNamespaceOutput</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the IdNamespace with a given name, if it exists.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.idnamespaces.get_id_namespace("some example string")
    # TODO: Handle 'response' of type GetIdNamespaceOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetIdNamespaceErrorBody
```

**Async**

```python
try:
    response = await async_client.idnamespaces.get_id_namespace("some example string")
    # TODO: Handle 'response' of type GetIdNamespaceOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetIdNamespaceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_namespace_name</code> | <code>str</code> | The name of the ID namespace. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_entity_resolution/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetIdNamespaceOutput](amazon_entity_resolution/models/get_id_namespace_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_entity_resolution/core/exceptions.py)&#91;[GetIdNamespaceErrorBody](amazon_entity_resolution/errors/get_id_namespace_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_entity_resolution/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_entity_resolution/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_entity_resolution/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_entity_resolution/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_entity_resolution/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_entity_resolution/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_id_namespaces(*, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ListIdNamespacesOutput</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of all ID namespaces.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.idnamespaces.list_id_namespaces()
    # TODO: Handle 'response' of type ListIdNamespacesOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListIdNamespacesErrorBody
```

**Async**

```python
try:
    response = await async_client.idnamespaces.list_id_namespaces()
    # TODO: Handle 'response' of type ListIdNamespacesOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListIdNamespacesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>next_token</code> | <code>str \| None</code> | The pagination token from the previous API call.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of IdNamespace objects returned per page.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_entity_resolution/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListIdNamespacesOutput](amazon_entity_resolution/models/list_id_namespaces_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_entity_resolution/core/exceptions.py)&#91;[ListIdNamespacesErrorBody](amazon_entity_resolution/errors/list_id_namespaces_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_entity_resolution/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_entity_resolution/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_entity_resolution/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_entity_resolution/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_entity_resolution/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_id_namespace(id_namespace_name: str, *, body: IdnamespacesRequestUpdateIdNamespace | IdnamespacesRequestUpdateIdNamespaceDict | None = None, request_options: RequestOptionsOrDict | None = None) -> UpdateIdNamespaceOutput</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates an existing ID namespace.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.idnamespaces.update_id_namespace("some example string")
    # TODO: Handle 'response' of type UpdateIdNamespaceOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateIdNamespaceErrorBody
```

**Async**

```python
try:
    response = await async_client.idnamespaces.update_id_namespace("some example string")
    # TODO: Handle 'response' of type UpdateIdNamespaceOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateIdNamespaceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_namespace_name</code> | <code>str</code> | The name of the ID namespace. |
| <code>body</code> | <code>[IdnamespacesRequestUpdateIdNamespace](amazon_entity_resolution/models/idnamespaces_request_update_id_namespace.py) \| [IdnamespacesRequestUpdateIdNamespaceDict](amazon_entity_resolution/models/idnamespaces_request_update_id_namespace.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_entity_resolution/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[UpdateIdNamespaceOutput](amazon_entity_resolution/models/update_id_namespace_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_entity_resolution/core/exceptions.py)&#91;[UpdateIdNamespaceErrorBody](amazon_entity_resolution/errors/update_id_namespace_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_entity_resolution/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_entity_resolution/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_entity_resolution/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_entity_resolution/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_entity_resolution/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_entity_resolution/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Jobs

> Source: [Jobs](amazon_entity_resolution/apis/jobs.py)

<details>
<summary><code>def get_id_mapping_job(workflow_name: str, job_id: str, *, request_options: RequestOptionsOrDict | None = None) -> GetIdMappingJobOutput</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the status, metrics, and errors (if there are any) that are associated with a job.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.jobs.get_id_mapping_job("some example string", "some example string")
    # TODO: Handle 'response' of type GetIdMappingJobOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetIdMappingJobErrorBody
```

**Async**

```python
try:
    response = await async_client.jobs.get_id_mapping_job("some example string", "some example string")
    # TODO: Handle 'response' of type GetIdMappingJobOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetIdMappingJobErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>workflow_name</code> | <code>str</code> | The name of the workflow. |
| <code>job_id</code> | <code>str</code> | The ID of the job. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_entity_resolution/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetIdMappingJobOutput](amazon_entity_resolution/models/get_id_mapping_job_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_entity_resolution/core/exceptions.py)&#91;[GetIdMappingJobErrorBody](amazon_entity_resolution/errors/get_id_mapping_job_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_entity_resolution/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_entity_resolution/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_entity_resolution/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_entity_resolution/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_entity_resolution/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_entity_resolution/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_matching_job(workflow_name: str, job_id: str, *, request_options: RequestOptionsOrDict | None = None) -> GetMatchingJobOutput</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the status, metrics, and errors (if there are any) that are associated with a job.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.jobs.get_matching_job("some example string", "some example string")
    # TODO: Handle 'response' of type GetMatchingJobOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetMatchingJobErrorBody
```

**Async**

```python
try:
    response = await async_client.jobs.get_matching_job("some example string", "some example string")
    # TODO: Handle 'response' of type GetMatchingJobOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetMatchingJobErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>workflow_name</code> | <code>str</code> | The name of the workflow. |
| <code>job_id</code> | <code>str</code> | The ID of the job. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_entity_resolution/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetMatchingJobOutput](amazon_entity_resolution/models/get_matching_job_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_entity_resolution/core/exceptions.py)&#91;[GetMatchingJobErrorBody](amazon_entity_resolution/errors/get_matching_job_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_entity_resolution/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_entity_resolution/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_entity_resolution/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_entity_resolution/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_entity_resolution/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_entity_resolution/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_id_mapping_jobs(workflow_name: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ListIdMappingJobsOutput</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all ID mapping jobs for a given workflow.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.jobs.list_id_mapping_jobs("some example string")
    # TODO: Handle 'response' of type ListIdMappingJobsOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListIdMappingJobsErrorBody
```

**Async**

```python
try:
    response = await async_client.jobs.list_id_mapping_jobs("some example string")
    # TODO: Handle 'response' of type ListIdMappingJobsOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListIdMappingJobsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>workflow_name</code> | <code>str</code> | The name of the workflow to be retrieved. |
| <code>next_token</code> | <code>str \| None</code> | The pagination token from the previous API call.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of objects returned per page.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_entity_resolution/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListIdMappingJobsOutput](amazon_entity_resolution/models/list_id_mapping_jobs_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_entity_resolution/core/exceptions.py)&#91;[ListIdMappingJobsErrorBody](amazon_entity_resolution/errors/list_id_mapping_jobs_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_entity_resolution/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_entity_resolution/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_entity_resolution/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_entity_resolution/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_entity_resolution/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_entity_resolution/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_matching_jobs(workflow_name: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ListMatchingJobsOutput</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all jobs for a given workflow.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.jobs.list_matching_jobs("some example string")
    # TODO: Handle 'response' of type ListMatchingJobsOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListMatchingJobsErrorBody
```

**Async**

```python
try:
    response = await async_client.jobs.list_matching_jobs("some example string")
    # TODO: Handle 'response' of type ListMatchingJobsOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListMatchingJobsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>workflow_name</code> | <code>str</code> | The name of the workflow to be retrieved. |
| <code>next_token</code> | <code>str \| None</code> | The pagination token from the previous API call.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of objects returned per page.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_entity_resolution/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListMatchingJobsOutput](amazon_entity_resolution/models/list_matching_jobs_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_entity_resolution/core/exceptions.py)&#91;[ListMatchingJobsErrorBody](amazon_entity_resolution/errors/list_matching_jobs_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_entity_resolution/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_entity_resolution/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_entity_resolution/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_entity_resolution/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_entity_resolution/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_entity_resolution/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_id_mapping_job(workflow_name: str, *, body: IdmappingworkflowsJobsRequest | IdmappingworkflowsJobsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> StartIdMappingJobOutput</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Starts the IdMappingJob of a workflow. The workflow must have previously been created using the CreateIdMappingWorkflow endpoint.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.jobs.start_id_mapping_job("some example string")
    # TODO: Handle 'response' of type StartIdMappingJobOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartIdMappingJobErrorBody
```

**Async**

```python
try:
    response = await async_client.jobs.start_id_mapping_job("some example string")
    # TODO: Handle 'response' of type StartIdMappingJobOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartIdMappingJobErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>workflow_name</code> | <code>str</code> | The name of the ID mapping job to be retrieved. |
| <code>body</code> | <code>[IdmappingworkflowsJobsRequest](amazon_entity_resolution/models/idmappingworkflows_jobs_request.py) \| [IdmappingworkflowsJobsRequestDict](amazon_entity_resolution/models/idmappingworkflows_jobs_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_entity_resolution/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[StartIdMappingJobOutput](amazon_entity_resolution/models/start_id_mapping_job_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_entity_resolution/core/exceptions.py)&#91;[StartIdMappingJobErrorBody](amazon_entity_resolution/errors/start_id_mapping_job_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ConflictException](amazon_entity_resolution/models/conflict_exception.py)</code> |
| 402 | <code>[ExceedsLimitException](amazon_entity_resolution/models/exceeds_limit_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_entity_resolution/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_entity_resolution/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_entity_resolution/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_entity_resolution/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_entity_resolution/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_matching_job(workflow_name: str, *, request_options: RequestOptionsOrDict | None = None) -> StartMatchingJobOutput</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Starts the MatchingJob of a workflow. The workflow must have previously been created using the CreateMatchingWorkflow endpoint.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.jobs.start_matching_job("some example string")
    # TODO: Handle 'response' of type StartMatchingJobOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartMatchingJobErrorBody
```

**Async**

```python
try:
    response = await async_client.jobs.start_matching_job("some example string")
    # TODO: Handle 'response' of type StartMatchingJobOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartMatchingJobErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>workflow_name</code> | <code>str</code> | The name of the matching job to be retrieved. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_entity_resolution/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[StartMatchingJobOutput](amazon_entity_resolution/models/start_matching_job_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_entity_resolution/core/exceptions.py)&#91;[StartMatchingJobErrorBody](amazon_entity_resolution/errors/start_matching_job_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ConflictException](amazon_entity_resolution/models/conflict_exception.py)</code> |
| 402 | <code>[ExceedsLimitException](amazon_entity_resolution/models/exceeds_limit_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_entity_resolution/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_entity_resolution/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_entity_resolution/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_entity_resolution/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_entity_resolution/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Matchingworkflows

> Source: [Matchingworkflows](amazon_entity_resolution/apis/matchingworkflows.py)

<details>
<summary><code>def create_matching_workflow(*, body: MatchingworkflowsRequest | MatchingworkflowsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateMatchingWorkflowOutput</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a matching workflow that defines the configuration for a data processing job. The workflow name must be unique. To modify an existing workflow, use UpdateMatchingWorkflow. For workflows where resolutionType is PROVIDER, incremental processing is not supported.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.matchingworkflows.create_matching_workflow()
    # TODO: Handle 'response' of type CreateMatchingWorkflowOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateMatchingWorkflowErrorBody
```

**Async**

```python
try:
    response = await async_client.matchingworkflows.create_matching_workflow()
    # TODO: Handle 'response' of type CreateMatchingWorkflowOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateMatchingWorkflowErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[MatchingworkflowsRequest](amazon_entity_resolution/models/matchingworkflows_request.py) \| [MatchingworkflowsRequestDict](amazon_entity_resolution/models/matchingworkflows_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_entity_resolution/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[CreateMatchingWorkflowOutput](amazon_entity_resolution/models/create_matching_workflow_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_entity_resolution/core/exceptions.py)&#91;[CreateMatchingWorkflowErrorBody](amazon_entity_resolution/errors/create_matching_workflow_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ConflictException](amazon_entity_resolution/models/conflict_exception.py)</code> |
| 402 | <code>[ExceedsLimitException](amazon_entity_resolution/models/exceeds_limit_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_entity_resolution/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_entity_resolution/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_entity_resolution/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_entity_resolution/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_matching_workflow(workflow_name: str, *, request_options: RequestOptionsOrDict | None = None) -> DeleteMatchingWorkflowOutput</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the MatchingWorkflow with a given name. This operation returns a ResourceNotFoundException if a workflow with the given name does not exist.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.matchingworkflows.delete_matching_workflow("some example string")
    # TODO: Handle 'response' of type DeleteMatchingWorkflowOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteMatchingWorkflowErrorBody
```

**Async**

```python
try:
    response = await async_client.matchingworkflows.delete_matching_workflow("some example string")
    # TODO: Handle 'response' of type DeleteMatchingWorkflowOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteMatchingWorkflowErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>workflow_name</code> | <code>str</code> | The name of the workflow to be retrieved. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_entity_resolution/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[DeleteMatchingWorkflowOutput](amazon_entity_resolution/models/delete_matching_workflow_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_entity_resolution/core/exceptions.py)&#91;[DeleteMatchingWorkflowErrorBody](amazon_entity_resolution/errors/delete_matching_workflow_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ConflictException](amazon_entity_resolution/models/conflict_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_entity_resolution/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_entity_resolution/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_entity_resolution/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_entity_resolution/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_entity_resolution/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_match_id(workflow_name: str, *, body: MatchingworkflowsMatchesRequest | MatchingworkflowsMatchesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> GetMatchIdOutput</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the corresponding Match ID of a customer record if the record has been processed in a rule-based matching workflow. You can call this API as a dry run of an incremental load on the rule-based matching workflow.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.matchingworkflows.get_match_id("some example string")
    # TODO: Handle 'response' of type GetMatchIdOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetMatchIdErrorBody
```

**Async**

```python
try:
    response = await async_client.matchingworkflows.get_match_id("some example string")
    # TODO: Handle 'response' of type GetMatchIdOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetMatchIdErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>workflow_name</code> | <code>str</code> | The name of the workflow. |
| <code>body</code> | <code>[MatchingworkflowsMatchesRequest](amazon_entity_resolution/models/matchingworkflows_matches_request.py) \| [MatchingworkflowsMatchesRequestDict](amazon_entity_resolution/models/matchingworkflows_matches_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_entity_resolution/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetMatchIdOutput](amazon_entity_resolution/models/get_match_id_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_entity_resolution/core/exceptions.py)&#91;[GetMatchIdErrorBody](amazon_entity_resolution/errors/get_match_id_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_entity_resolution/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_entity_resolution/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_entity_resolution/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_entity_resolution/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_entity_resolution/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_entity_resolution/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_matching_job2(workflow_name: str, job_id: str, *, request_options: RequestOptionsOrDict | None = None) -> GetMatchingJobOutput</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the status, metrics, and errors (if there are any) that are associated with a job.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.matchingworkflows.get_matching_job2("some example string", "some example string")
    # TODO: Handle 'response' of type GetMatchingJobOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetMatchingJob2ErrorBody
```

**Async**

```python
try:
    response = await async_client.matchingworkflows.get_matching_job2("some example string", "some example string")
    # TODO: Handle 'response' of type GetMatchingJobOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetMatchingJob2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>workflow_name</code> | <code>str</code> | The name of the workflow. |
| <code>job_id</code> | <code>str</code> | The ID of the job. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_entity_resolution/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetMatchingJobOutput](amazon_entity_resolution/models/get_matching_job_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_entity_resolution/core/exceptions.py)&#91;[GetMatchingJob2ErrorBody](amazon_entity_resolution/errors/get_matching_job2_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_entity_resolution/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_entity_resolution/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_entity_resolution/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_entity_resolution/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_entity_resolution/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_entity_resolution/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_matching_workflow(workflow_name: str, *, request_options: RequestOptionsOrDict | None = None) -> GetMatchingWorkflowOutput</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the MatchingWorkflow with a given name, if it exists.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.matchingworkflows.get_matching_workflow("some example string")
    # TODO: Handle 'response' of type GetMatchingWorkflowOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetMatchingWorkflowErrorBody
```

**Async**

```python
try:
    response = await async_client.matchingworkflows.get_matching_workflow("some example string")
    # TODO: Handle 'response' of type GetMatchingWorkflowOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetMatchingWorkflowErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>workflow_name</code> | <code>str</code> | The name of the workflow. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_entity_resolution/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetMatchingWorkflowOutput](amazon_entity_resolution/models/get_matching_workflow_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_entity_resolution/core/exceptions.py)&#91;[GetMatchingWorkflowErrorBody](amazon_entity_resolution/errors/get_matching_workflow_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_entity_resolution/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_entity_resolution/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_entity_resolution/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_entity_resolution/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_entity_resolution/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_entity_resolution/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_matching_jobs2(workflow_name: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ListMatchingJobsOutput</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all jobs for a given workflow.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.matchingworkflows.list_matching_jobs2("some example string")
    # TODO: Handle 'response' of type ListMatchingJobsOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListMatchingJobs2ErrorBody
```

**Async**

```python
try:
    response = await async_client.matchingworkflows.list_matching_jobs2("some example string")
    # TODO: Handle 'response' of type ListMatchingJobsOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListMatchingJobs2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>workflow_name</code> | <code>str</code> | The name of the workflow to be retrieved. |
| <code>next_token</code> | <code>str \| None</code> | The pagination token from the previous API call.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of objects returned per page.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_entity_resolution/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListMatchingJobsOutput](amazon_entity_resolution/models/list_matching_jobs_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_entity_resolution/core/exceptions.py)&#91;[ListMatchingJobs2ErrorBody](amazon_entity_resolution/errors/list_matching_jobs2_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_entity_resolution/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_entity_resolution/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_entity_resolution/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_entity_resolution/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_entity_resolution/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_entity_resolution/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_matching_workflows(*, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ListMatchingWorkflowsOutput</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of all the MatchingWorkflows that have been created for an Amazon Web Services account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.matchingworkflows.list_matching_workflows()
    # TODO: Handle 'response' of type ListMatchingWorkflowsOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListMatchingWorkflowsErrorBody
```

**Async**

```python
try:
    response = await async_client.matchingworkflows.list_matching_workflows()
    # TODO: Handle 'response' of type ListMatchingWorkflowsOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListMatchingWorkflowsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>next_token</code> | <code>str \| None</code> | The pagination token from the previous API call.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of objects returned per page.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_entity_resolution/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListMatchingWorkflowsOutput](amazon_entity_resolution/models/list_matching_workflows_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_entity_resolution/core/exceptions.py)&#91;[ListMatchingWorkflowsErrorBody](amazon_entity_resolution/errors/list_matching_workflows_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_entity_resolution/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_entity_resolution/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_entity_resolution/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_entity_resolution/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_entity_resolution/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_matching_job2(workflow_name: str, *, request_options: RequestOptionsOrDict | None = None) -> StartMatchingJobOutput</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Starts the MatchingJob of a workflow. The workflow must have previously been created using the CreateMatchingWorkflow endpoint.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.matchingworkflows.start_matching_job2("some example string")
    # TODO: Handle 'response' of type StartMatchingJobOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartMatchingJob2ErrorBody
```

**Async**

```python
try:
    response = await async_client.matchingworkflows.start_matching_job2("some example string")
    # TODO: Handle 'response' of type StartMatchingJobOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartMatchingJob2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>workflow_name</code> | <code>str</code> | The name of the matching job to be retrieved. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_entity_resolution/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[StartMatchingJobOutput](amazon_entity_resolution/models/start_matching_job_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_entity_resolution/core/exceptions.py)&#91;[StartMatchingJob2ErrorBody](amazon_entity_resolution/errors/start_matching_job2_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ConflictException](amazon_entity_resolution/models/conflict_exception.py)</code> |
| 402 | <code>[ExceedsLimitException](amazon_entity_resolution/models/exceeds_limit_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_entity_resolution/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_entity_resolution/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_entity_resolution/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_entity_resolution/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_entity_resolution/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_matching_workflow(workflow_name: str, *, body: MatchingworkflowsRequestUpdateMatchingWorkflow | MatchingworkflowsRequestUpdateMatchingWorkflowDict | None = None, request_options: RequestOptionsOrDict | None = None) -> UpdateMatchingWorkflowOutput</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates an existing matching workflow. The workflow must already exist for this operation to succeed. For workflows where resolutionType is PROVIDER, incremental processing is not supported.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.matchingworkflows.update_matching_workflow("some example string")
    # TODO: Handle 'response' of type UpdateMatchingWorkflowOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateMatchingWorkflowErrorBody
```

**Async**

```python
try:
    response = await async_client.matchingworkflows.update_matching_workflow("some example string")
    # TODO: Handle 'response' of type UpdateMatchingWorkflowOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateMatchingWorkflowErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>workflow_name</code> | <code>str</code> | The name of the workflow to be retrieved. |
| <code>body</code> | <code>[MatchingworkflowsRequestUpdateMatchingWorkflow](amazon_entity_resolution/models/matchingworkflows_request_update_matching_workflow.py) \| [MatchingworkflowsRequestUpdateMatchingWorkflowDict](amazon_entity_resolution/models/matchingworkflows_request_update_matching_workflow.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_entity_resolution/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[UpdateMatchingWorkflowOutput](amazon_entity_resolution/models/update_matching_workflow_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_entity_resolution/core/exceptions.py)&#91;[UpdateMatchingWorkflowErrorBody](amazon_entity_resolution/errors/update_matching_workflow_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_entity_resolution/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_entity_resolution/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_entity_resolution/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_entity_resolution/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_entity_resolution/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_entity_resolution/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Operations

> Source: [Operations](amazon_entity_resolution/apis/operations.py)

<details>
<summary><code>def batch_delete_unique_id(workflow_name: str, unique_ids: list[str], *, input_source: str | None = None, request_options: RequestOptionsOrDict | None = None) -> BatchDeleteUniqueIdOutput</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes multiple unique IDs in a matching workflow.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.batch_delete_unique_id("some example string", ["some example string"])
    # TODO: Handle 'response' of type BatchDeleteUniqueIdOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchDeleteUniqueIdErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.batch_delete_unique_id("some example string", ["some example string"])
    # TODO: Handle 'response' of type BatchDeleteUniqueIdOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchDeleteUniqueIdErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>workflow_name</code> | <code>str</code> | The name of the workflow. |
| <code>unique_ids</code> | <code>list&#91;str&#93;</code> | The unique IDs to delete. |
| <code>input_source</code> | <code>str \| None</code> | The input source for the batch delete unique ID operation.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_entity_resolution/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[BatchDeleteUniqueIdOutput](amazon_entity_resolution/models/batch_delete_unique_id_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_entity_resolution/core/exceptions.py)&#91;[BatchDeleteUniqueIdErrorBody](amazon_entity_resolution/errors/batch_delete_unique_id_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_entity_resolution/models/validation_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_entity_resolution/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_entity_resolution/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_entity_resolution/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def generate_match_id(workflow_name: str, *, body: MatchingworkflowsGenerateMatchesRequest | MatchingworkflowsGenerateMatchesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> GenerateMatchIdOutput</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Generates or retrieves Match IDs for records using a rule-based matching workflow. When you call this operation, it processes your records against the workflow's matching rules to identify potential matches. For existing records, it retrieves their Match IDs and associated rules. For records without matches, it generates new Match IDs. The operation saves results to Amazon S3. The processing type (processingType) you choose affects both the accuracy and response time of the operation. Additional charges apply for each API call, whether made through the Entity Resolution console or directly via the API. The rule-based matching workflow must exist and be active before calling this operation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.generate_match_id("some example string")
    # TODO: Handle 'response' of type GenerateMatchIdOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GenerateMatchIdErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.generate_match_id("some example string")
    # TODO: Handle 'response' of type GenerateMatchIdOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GenerateMatchIdErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>workflow_name</code> | <code>str</code> | The name of the rule-based matching workflow. |
| <code>body</code> | <code>[MatchingworkflowsGenerateMatchesRequest](amazon_entity_resolution/models/matchingworkflows_generate_matches_request.py) \| [MatchingworkflowsGenerateMatchesRequestDict](amazon_entity_resolution/models/matchingworkflows_generate_matches_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_entity_resolution/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GenerateMatchIdOutput](amazon_entity_resolution/models/generate_match_id_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_entity_resolution/core/exceptions.py)&#91;[GenerateMatchIdErrorBody](amazon_entity_resolution/errors/generate_match_id_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_entity_resolution/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_entity_resolution/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_entity_resolution/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_entity_resolution/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_entity_resolution/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_entity_resolution/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_provider_service(provider_name: str, provider_service_name: str, *, request_options: RequestOptionsOrDict | None = None) -> GetProviderServiceOutput</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the ProviderService of a given name.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.get_provider_service("some example string", "some example string")
    # TODO: Handle 'response' of type GetProviderServiceOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetProviderServiceErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.get_provider_service("some example string", "some example string")
    # TODO: Handle 'response' of type GetProviderServiceOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetProviderServiceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>provider_name</code> | <code>str</code> | The name of the provider. This name is typically the company name. |
| <code>provider_service_name</code> | <code>str</code> | The ARN (Amazon Resource Name) of the product that the provider service provides. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_entity_resolution/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetProviderServiceOutput](amazon_entity_resolution/models/get_provider_service_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_entity_resolution/core/exceptions.py)&#91;[GetProviderServiceErrorBody](amazon_entity_resolution/errors/get_provider_service_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_entity_resolution/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_entity_resolution/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_entity_resolution/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_entity_resolution/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_entity_resolution/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_entity_resolution/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_provider_services(*, next_token: str | None = None, max_results: int | None = None, provider_name: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ListProviderServicesOutput</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of all the ProviderServices that are available in this Amazon Web Services Region.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.list_provider_services()
    # TODO: Handle 'response' of type ListProviderServicesOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListProviderServicesErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.list_provider_services()
    # TODO: Handle 'response' of type ListProviderServicesOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListProviderServicesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>next_token</code> | <code>str \| None</code> | The pagination token from the previous API call.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of objects returned per page.<br>**Default**: <code>None</code> |
| <code>provider_name</code> | <code>str \| None</code> | The name of the provider. This name is typically the company name.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_entity_resolution/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListProviderServicesOutput](amazon_entity_resolution/models/list_provider_services_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_entity_resolution/core/exceptions.py)&#91;[ListProviderServicesErrorBody](amazon_entity_resolution/errors/list_provider_services_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_entity_resolution/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_entity_resolution/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_entity_resolution/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_entity_resolution/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_entity_resolution/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Policies

> Source: [Policies](amazon_entity_resolution/apis/policies.py)

<details>
<summary><code>def add_policy_statement(arn: str, statement_id: str, *, body: PoliciesRequest | PoliciesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> AddPolicyStatementOutput</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds a policy statement object. To retrieve a list of existing policy statements, use the GetPolicy API.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.policies.add_policy_statement("some example string", "some example string")
    # TODO: Handle 'response' of type AddPolicyStatementOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AddPolicyStatementErrorBody
```

**Async**

```python
try:
    response = await async_client.policies.add_policy_statement("some example string", "some example string")
    # TODO: Handle 'response' of type AddPolicyStatementOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AddPolicyStatementErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>arn</code> | <code>str</code> | The Amazon Resource Name (ARN) of the resource that will be accessed by the principal. |
| <code>statement_id</code> | <code>str</code> | A statement identifier that differentiates the statement from others in the same policy. |
| <code>body</code> | <code>[PoliciesRequest](amazon_entity_resolution/models/policies_request.py) \| [PoliciesRequestDict](amazon_entity_resolution/models/policies_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_entity_resolution/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[AddPolicyStatementOutput](amazon_entity_resolution/models/add_policy_statement_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_entity_resolution/core/exceptions.py)&#91;[AddPolicyStatementErrorBody](amazon_entity_resolution/errors/add_policy_statement_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ConflictException](amazon_entity_resolution/models/conflict_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_entity_resolution/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_entity_resolution/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_entity_resolution/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_entity_resolution/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_entity_resolution/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_policy_statement(arn: str, statement_id: str, *, request_options: RequestOptionsOrDict | None = None) -> DeletePolicyStatementOutput</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the policy statement.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.policies.delete_policy_statement("some example string", "some example string")
    # TODO: Handle 'response' of type DeletePolicyStatementOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeletePolicyStatementErrorBody
```

**Async**

```python
try:
    response = await async_client.policies.delete_policy_statement("some example string", "some example string")
    # TODO: Handle 'response' of type DeletePolicyStatementOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeletePolicyStatementErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>arn</code> | <code>str</code> | The ARN of the resource for which the policy need to be deleted. |
| <code>statement_id</code> | <code>str</code> | A statement identifier that differentiates the statement from others in the same policy. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_entity_resolution/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[DeletePolicyStatementOutput](amazon_entity_resolution/models/delete_policy_statement_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_entity_resolution/core/exceptions.py)&#91;[DeletePolicyStatementErrorBody](amazon_entity_resolution/errors/delete_policy_statement_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ConflictException](amazon_entity_resolution/models/conflict_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_entity_resolution/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_entity_resolution/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_entity_resolution/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_entity_resolution/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_entity_resolution/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_policy(arn: str, *, request_options: RequestOptionsOrDict | None = None) -> GetPolicyOutput</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the resource-based policy.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.policies.get_policy("some example string")
    # TODO: Handle 'response' of type GetPolicyOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetPolicyErrorBody
```

**Async**

```python
try:
    response = await async_client.policies.get_policy("some example string")
    # TODO: Handle 'response' of type GetPolicyOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetPolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>arn</code> | <code>str</code> | The Amazon Resource Name (ARN) of the resource for which the policy need to be returned. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_entity_resolution/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetPolicyOutput](amazon_entity_resolution/models/get_policy_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_entity_resolution/core/exceptions.py)&#91;[GetPolicyErrorBody](amazon_entity_resolution/errors/get_policy_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_entity_resolution/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_entity_resolution/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_entity_resolution/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_entity_resolution/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_entity_resolution/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_entity_resolution/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_policy(arn: str, *, body: PoliciesRequestPutPolicy | PoliciesRequestPutPolicyDict | None = None, request_options: RequestOptionsOrDict | None = None) -> PutPolicyOutput</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the resource-based policy.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.policies.put_policy("some example string")
    # TODO: Handle 'response' of type PutPolicyOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutPolicyErrorBody
```

**Async**

```python
try:
    response = await async_client.policies.put_policy("some example string")
    # TODO: Handle 'response' of type PutPolicyOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutPolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>arn</code> | <code>str</code> | The Amazon Resource Name (ARN) of the resource for which the policy needs to be updated. |
| <code>body</code> | <code>[PoliciesRequestPutPolicy](amazon_entity_resolution/models/policies_request_put_policy.py) \| [PoliciesRequestPutPolicyDict](amazon_entity_resolution/models/policies_request_put_policy.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_entity_resolution/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[PutPolicyOutput](amazon_entity_resolution/models/put_policy_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_entity_resolution/core/exceptions.py)&#91;[PutPolicyErrorBody](amazon_entity_resolution/errors/put_policy_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ConflictException](amazon_entity_resolution/models/conflict_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_entity_resolution/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_entity_resolution/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_entity_resolution/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_entity_resolution/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_entity_resolution/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Schemas

> Source: [Schemas](amazon_entity_resolution/apis/schemas.py)

<details>
<summary><code>def create_schema_mapping(*, body: SchemasRequest | SchemasRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateSchemaMappingOutput</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a schema mapping, which defines the schema of the input customer records table. The SchemaMapping also provides Entity Resolution with some metadata about the table, such as the attribute types of the columns and which columns to match on.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.schemas.create_schema_mapping()
    # TODO: Handle 'response' of type CreateSchemaMappingOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateSchemaMappingErrorBody
```

**Async**

```python
try:
    response = await async_client.schemas.create_schema_mapping()
    # TODO: Handle 'response' of type CreateSchemaMappingOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateSchemaMappingErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[SchemasRequest](amazon_entity_resolution/models/schemas_request.py) \| [SchemasRequestDict](amazon_entity_resolution/models/schemas_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_entity_resolution/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[CreateSchemaMappingOutput](amazon_entity_resolution/models/create_schema_mapping_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_entity_resolution/core/exceptions.py)&#91;[CreateSchemaMappingErrorBody](amazon_entity_resolution/errors/create_schema_mapping_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ConflictException](amazon_entity_resolution/models/conflict_exception.py)</code> |
| 402 | <code>[ExceedsLimitException](amazon_entity_resolution/models/exceeds_limit_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_entity_resolution/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_entity_resolution/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_entity_resolution/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_entity_resolution/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_schema_mapping(schema_name: str, *, request_options: RequestOptionsOrDict | None = None) -> DeleteSchemaMappingOutput</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the SchemaMapping with a given name. This operation returns a ResourceNotFoundException if a schema with the given name does not exist. This operation will fail if there is a MatchingWorkflow object that references the SchemaMapping in the workflow's InputSourceConfig.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.schemas.delete_schema_mapping("some example string")
    # TODO: Handle 'response' of type DeleteSchemaMappingOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteSchemaMappingErrorBody
```

**Async**

```python
try:
    response = await async_client.schemas.delete_schema_mapping("some example string")
    # TODO: Handle 'response' of type DeleteSchemaMappingOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteSchemaMappingErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>schema_name</code> | <code>str</code> | The name of the schema to delete. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_entity_resolution/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[DeleteSchemaMappingOutput](amazon_entity_resolution/models/delete_schema_mapping_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_entity_resolution/core/exceptions.py)&#91;[DeleteSchemaMappingErrorBody](amazon_entity_resolution/errors/delete_schema_mapping_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ConflictException](amazon_entity_resolution/models/conflict_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_entity_resolution/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_entity_resolution/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_entity_resolution/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_entity_resolution/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_entity_resolution/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_schema_mapping(schema_name: str, *, request_options: RequestOptionsOrDict | None = None) -> GetSchemaMappingOutput</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the SchemaMapping of a given name.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.schemas.get_schema_mapping("some example string")
    # TODO: Handle 'response' of type GetSchemaMappingOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetSchemaMappingErrorBody
```

**Async**

```python
try:
    response = await async_client.schemas.get_schema_mapping("some example string")
    # TODO: Handle 'response' of type GetSchemaMappingOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetSchemaMappingErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>schema_name</code> | <code>str</code> | The name of the schema to be retrieved. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_entity_resolution/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetSchemaMappingOutput](amazon_entity_resolution/models/get_schema_mapping_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_entity_resolution/core/exceptions.py)&#91;[GetSchemaMappingErrorBody](amazon_entity_resolution/errors/get_schema_mapping_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_entity_resolution/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_entity_resolution/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_entity_resolution/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_entity_resolution/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_entity_resolution/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_entity_resolution/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_schema_mappings(*, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ListSchemaMappingsOutput</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of all the SchemaMappings that have been created for an Amazon Web Services account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.schemas.list_schema_mappings()
    # TODO: Handle 'response' of type ListSchemaMappingsOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListSchemaMappingsErrorBody
```

**Async**

```python
try:
    response = await async_client.schemas.list_schema_mappings()
    # TODO: Handle 'response' of type ListSchemaMappingsOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListSchemaMappingsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>next_token</code> | <code>str \| None</code> | The pagination token from the previous API call.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of objects returned per page.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_entity_resolution/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListSchemaMappingsOutput](amazon_entity_resolution/models/list_schema_mappings_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_entity_resolution/core/exceptions.py)&#91;[ListSchemaMappingsErrorBody](amazon_entity_resolution/errors/list_schema_mappings_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_entity_resolution/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_entity_resolution/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_entity_resolution/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_entity_resolution/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_entity_resolution/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_schema_mapping(schema_name: str, *, body: SchemasRequestUpdateSchemaMapping | SchemasRequestUpdateSchemaMappingDict | None = None, request_options: RequestOptionsOrDict | None = None) -> UpdateSchemaMappingOutput</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a schema mapping. A schema is immutable if it is being used by a workflow. Therefore, you can't update a schema mapping if it's associated with a workflow.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.schemas.update_schema_mapping("some example string")
    # TODO: Handle 'response' of type UpdateSchemaMappingOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateSchemaMappingErrorBody
```

**Async**

```python
try:
    response = await async_client.schemas.update_schema_mapping("some example string")
    # TODO: Handle 'response' of type UpdateSchemaMappingOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateSchemaMappingErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>schema_name</code> | <code>str</code> | The name of the schema. There can't be multiple SchemaMappings with the same name. |
| <code>body</code> | <code>[SchemasRequestUpdateSchemaMapping](amazon_entity_resolution/models/schemas_request_update_schema_mapping.py) \| [SchemasRequestUpdateSchemaMappingDict](amazon_entity_resolution/models/schemas_request_update_schema_mapping.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_entity_resolution/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[UpdateSchemaMappingOutput](amazon_entity_resolution/models/update_schema_mapping_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_entity_resolution/core/exceptions.py)&#91;[UpdateSchemaMappingErrorBody](amazon_entity_resolution/errors/update_schema_mapping_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ConflictException](amazon_entity_resolution/models/conflict_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_entity_resolution/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_entity_resolution/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_entity_resolution/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_entity_resolution/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_entity_resolution/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Tags

> Source: [Tags](amazon_entity_resolution/apis/tags.py)

<details>
<summary><code>def list_tags_for_resource(resource_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> ListTagsForResourceOutput</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Displays the tags associated with an Entity Resolution resource. In Entity Resolution, SchemaMapping, and MatchingWorkflow can be tagged.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.tags.list_tags_for_resource("some example string")
    # TODO: Handle 'response' of type ListTagsForResourceOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTagsForResourceErrorBody
```

**Async**

```python
try:
    response = await async_client.tags.list_tags_for_resource("some example string")
    # TODO: Handle 'response' of type ListTagsForResourceOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTagsForResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The ARN of the resource for which you want to view tags. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_entity_resolution/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListTagsForResourceOutput](amazon_entity_resolution/models/list_tags_for_resource_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_entity_resolution/core/exceptions.py)&#91;[ListTagsForResourceErrorBody](amazon_entity_resolution/errors/list_tags_for_resource_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_entity_resolution/models/validation_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_entity_resolution/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_entity_resolution/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_entity_resolution/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def tag_resource(resource_arn: str, *, body: ListTagsForResourceOutput | ListTagsForResourceOutputDict | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Assigns one or more tags (key-value pairs) to the specified Entity Resolution resource. Tags can help you organize and categorize your resources. You can also use them to scope user permissions by granting a user permission to access or change only resources with certain tag values. In Entity Resolution, SchemaMapping and MatchingWorkflow can be tagged. Tags don't have any semantic meaning to Amazon Web Services and are interpreted strictly as strings of characters. You can use the TagResource action with a resource that already has tags. If you specify a new tag key, this tag is appended to the list of tags associated with the resource. If you specify a tag key that is already associated with the resource, the new tag value that you specify replaces the previous value for that tag.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.tags.tag_resource("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type TagResourceErrorBody
```

**Async**

```python
try:
    response = await async_client.tags.tag_resource("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type TagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The ARN of the resource for which you want to view tags. |
| <code>body</code> | <code>[ListTagsForResourceOutput](amazon_entity_resolution/models/list_tags_for_resource_output.py) \| [ListTagsForResourceOutputDict](amazon_entity_resolution/models/list_tags_for_resource_output.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_entity_resolution/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_entity_resolution/core/exceptions.py)&#91;[TagResourceErrorBody](amazon_entity_resolution/errors/tag_resource_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_entity_resolution/models/validation_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_entity_resolution/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_entity_resolution/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_entity_resolution/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def untag_resource(resource_arn: str, tag_keys: list[str], *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes one or more tags from the specified Entity Resolution resource. In Entity Resolution, SchemaMapping, and MatchingWorkflow can be tagged.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.tags.untag_resource("some example string", ["some example string"])
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UntagResourceErrorBody
```

**Async**

```python
try:
    response = await async_client.tags.untag_resource("some example string", ["some example string"])
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UntagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The ARN of the resource for which you want to untag. |
| <code>tag_keys</code> | <code>list&#91;str&#93;</code> | The list of tag keys to remove from the resource. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_entity_resolution/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_entity_resolution/core/exceptions.py)&#91;[UntagResourceErrorBody](amazon_entity_resolution/errors/untag_resource_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[ResourceNotFoundException](amazon_entity_resolution/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_entity_resolution/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_entity_resolution/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

