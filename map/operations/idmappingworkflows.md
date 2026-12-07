<!-- Generated file — do not edit; regenerated with the SDK. -->

# Idmappingworkflows — operations

Accessor: `client.idmappingworkflows` · Source: `amazon_entity_resolution/apis/idmappingworkflows.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.idmappingworkflows.create_id_mapping_workflow

- **Route**: `POST /idmappingworkflows`
- **Auth**: `sigv4`
- **Signature**: `def create_id_mapping_workflow(*, body: IdmappingworkflowsRequest | IdmappingworkflowsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateIdMappingWorkflowOutput`
- **Returns (raw)**: `ApiResult[CreateIdMappingWorkflowOutput, CreateIdMappingWorkflowErrorBody]`
- **Error**: `CreateIdMappingWorkflowErrorBody` — **Case A (typed)**
- **Error arms**: `ConflictException` [400] · `ExceedsLimitException` [402] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `IdmappingworkflowsRequest` | `amazon_entity_resolution/models/idmappingworkflows_request.py` |
| `IdmappingworkflowsRequestDict` | `amazon_entity_resolution/models/idmappingworkflows_request.py` |
| `CreateIdMappingWorkflowOutput` | `amazon_entity_resolution/models/create_id_mapping_workflow_output.py` |
| `CreateIdMappingWorkflowErrorBody` | `amazon_entity_resolution/errors/create_id_mapping_workflow_error.py` |
| `ConflictException` | `amazon_entity_resolution/models/conflict_exception.py` |
| `ExceedsLimitException` | `amazon_entity_resolution/models/exceeds_limit_exception.py` |
| `AccessDeniedException` | `amazon_entity_resolution/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_entity_resolution/models/throttling_exception.py` |
| `InternalServerException` | `amazon_entity_resolution/models/internal_server_exception.py` |

### client.idmappingworkflows.delete_id_mapping_workflow

- **Route**: `DELETE /idmappingworkflows/{workflowName}`
- **Auth**: `sigv4`
- **Signature**: `def delete_id_mapping_workflow(workflow_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `workflow_name`
- **Params**: `workflow_name` — path `workflowName`
- **Returns (parsed)**: `DeleteIdMappingWorkflowOutput`
- **Returns (raw)**: `ApiResult[DeleteIdMappingWorkflowOutput, DeleteIdMappingWorkflowErrorBody]`
- **Error**: `DeleteIdMappingWorkflowErrorBody` — **Case A (typed)**
- **Error arms**: `ConflictException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteIdMappingWorkflowOutput` | `amazon_entity_resolution/models/delete_id_mapping_workflow_output.py` |
| `DeleteIdMappingWorkflowErrorBody` | `amazon_entity_resolution/errors/delete_id_mapping_workflow_error.py` |
| `ConflictException` | `amazon_entity_resolution/models/conflict_exception.py` |
| `AccessDeniedException` | `amazon_entity_resolution/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_entity_resolution/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_entity_resolution/models/throttling_exception.py` |
| `InternalServerException` | `amazon_entity_resolution/models/internal_server_exception.py` |

### client.idmappingworkflows.get_id_mapping_workflow

- **Route**: `GET /idmappingworkflows/{workflowName}`
- **Auth**: `sigv4`
- **Signature**: `def get_id_mapping_workflow(workflow_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `workflow_name`
- **Params**: `workflow_name` — path `workflowName`
- **Returns (parsed)**: `GetIdMappingWorkflowOutput`
- **Returns (raw)**: `ApiResult[GetIdMappingWorkflowOutput, GetIdMappingWorkflowErrorBody]`
- **Error**: `GetIdMappingWorkflowErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetIdMappingWorkflowOutput` | `amazon_entity_resolution/models/get_id_mapping_workflow_output.py` |
| `GetIdMappingWorkflowErrorBody` | `amazon_entity_resolution/errors/get_id_mapping_workflow_error.py` |
| `ValidationException` | `amazon_entity_resolution/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_entity_resolution/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_entity_resolution/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_entity_resolution/models/throttling_exception.py` |
| `InternalServerException` | `amazon_entity_resolution/models/internal_server_exception.py` |

### client.idmappingworkflows.list_id_mapping_workflows

- **Route**: `GET /idmappingworkflows`
- **Auth**: `sigv4`
- **Signature**: `def list_id_mapping_workflows(*, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListIdMappingWorkflowsOutput`
- **Returns (raw)**: `ApiResult[ListIdMappingWorkflowsOutput, ListIdMappingWorkflowsErrorBody]`
- **Error**: `ListIdMappingWorkflowsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListIdMappingWorkflowsOutput` | `amazon_entity_resolution/models/list_id_mapping_workflows_output.py` |
| `ListIdMappingWorkflowsErrorBody` | `amazon_entity_resolution/errors/list_id_mapping_workflows_error.py` |
| `ValidationException` | `amazon_entity_resolution/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_entity_resolution/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_entity_resolution/models/throttling_exception.py` |
| `InternalServerException` | `amazon_entity_resolution/models/internal_server_exception.py` |

### client.idmappingworkflows.update_id_mapping_workflow

- **Route**: `PUT /idmappingworkflows/{workflowName}`
- **Auth**: `sigv4`
- **Signature**: `def update_id_mapping_workflow(workflow_name: str, *, body: IdmappingworkflowsRequestUpdateIdMappingWorkflow | IdmappingworkflowsRequestUpdateIdMappingWorkflowDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `workflow_name`
- **Params**: `workflow_name` — path `workflowName` · `body` — JSON body
- **Returns (parsed)**: `UpdateIdMappingWorkflowOutput`
- **Returns (raw)**: `ApiResult[UpdateIdMappingWorkflowOutput, UpdateIdMappingWorkflowErrorBody]`
- **Error**: `UpdateIdMappingWorkflowErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `IdmappingworkflowsRequestUpdateIdMappingWorkflow` | `amazon_entity_resolution/models/idmappingworkflows_request_update_id_mapping_workflow.py` |
| `IdmappingworkflowsRequestUpdateIdMappingWorkflowDict` | `amazon_entity_resolution/models/idmappingworkflows_request_update_id_mapping_workflow.py` |
| `UpdateIdMappingWorkflowOutput` | `amazon_entity_resolution/models/update_id_mapping_workflow_output.py` |
| `UpdateIdMappingWorkflowErrorBody` | `amazon_entity_resolution/errors/update_id_mapping_workflow_error.py` |
| `ValidationException` | `amazon_entity_resolution/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_entity_resolution/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_entity_resolution/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_entity_resolution/models/throttling_exception.py` |
| `InternalServerException` | `amazon_entity_resolution/models/internal_server_exception.py` |

