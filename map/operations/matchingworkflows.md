<!-- Generated file — do not edit; regenerated with the SDK. -->

# Matchingworkflows — operations

Accessor: `client.matchingworkflows` · Source: `amazon_entity_resolution/apis/matchingworkflows.py` · 9 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.matchingworkflows.create_matching_workflow

- **Route**: `POST /matchingworkflows`
- **Auth**: `sigv4`
- **Signature**: `def create_matching_workflow(*, body: MatchingworkflowsRequest | MatchingworkflowsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateMatchingWorkflowOutput`
- **Returns (raw)**: `ApiResult[CreateMatchingWorkflowOutput, CreateMatchingWorkflowErrorBody]`
- **Error**: `CreateMatchingWorkflowErrorBody` — **Case A (typed)**
- **Error arms**: `ConflictException` [400] · `ExceedsLimitException` [402] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `MatchingworkflowsRequest` | `amazon_entity_resolution/models/matchingworkflows_request.py` |
| `MatchingworkflowsRequestDict` | `amazon_entity_resolution/models/matchingworkflows_request.py` |
| `CreateMatchingWorkflowOutput` | `amazon_entity_resolution/models/create_matching_workflow_output.py` |
| `CreateMatchingWorkflowErrorBody` | `amazon_entity_resolution/errors/create_matching_workflow_error.py` |
| `ConflictException` | `amazon_entity_resolution/models/conflict_exception.py` |
| `ExceedsLimitException` | `amazon_entity_resolution/models/exceeds_limit_exception.py` |
| `AccessDeniedException` | `amazon_entity_resolution/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_entity_resolution/models/throttling_exception.py` |
| `InternalServerException` | `amazon_entity_resolution/models/internal_server_exception.py` |

### client.matchingworkflows.delete_matching_workflow

- **Route**: `DELETE /matchingworkflows/{workflowName}`
- **Auth**: `sigv4`
- **Signature**: `def delete_matching_workflow(workflow_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `workflow_name`
- **Params**: `workflow_name` — path `workflowName`
- **Returns (parsed)**: `DeleteMatchingWorkflowOutput`
- **Returns (raw)**: `ApiResult[DeleteMatchingWorkflowOutput, DeleteMatchingWorkflowErrorBody]`
- **Error**: `DeleteMatchingWorkflowErrorBody` — **Case A (typed)**
- **Error arms**: `ConflictException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteMatchingWorkflowOutput` | `amazon_entity_resolution/models/delete_matching_workflow_output.py` |
| `DeleteMatchingWorkflowErrorBody` | `amazon_entity_resolution/errors/delete_matching_workflow_error.py` |
| `ConflictException` | `amazon_entity_resolution/models/conflict_exception.py` |
| `AccessDeniedException` | `amazon_entity_resolution/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_entity_resolution/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_entity_resolution/models/throttling_exception.py` |
| `InternalServerException` | `amazon_entity_resolution/models/internal_server_exception.py` |

### client.matchingworkflows.get_match_id

- **Route**: `POST /matchingworkflows/{workflowName}/matches`
- **Auth**: `sigv4`
- **Signature**: `def get_match_id(workflow_name: str, *, body: MatchingworkflowsMatchesRequest | MatchingworkflowsMatchesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `workflow_name`
- **Params**: `workflow_name` — path `workflowName` · `body` — JSON body
- **Returns (parsed)**: `GetMatchIdOutput`
- **Returns (raw)**: `ApiResult[GetMatchIdOutput, GetMatchIdErrorBody]`
- **Error**: `GetMatchIdErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `MatchingworkflowsMatchesRequest` | `amazon_entity_resolution/models/matchingworkflows_matches_request.py` |
| `MatchingworkflowsMatchesRequestDict` | `amazon_entity_resolution/models/matchingworkflows_matches_request.py` |
| `GetMatchIdOutput` | `amazon_entity_resolution/models/get_match_id_output.py` |
| `GetMatchIdErrorBody` | `amazon_entity_resolution/errors/get_match_id_error.py` |
| `ValidationException` | `amazon_entity_resolution/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_entity_resolution/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_entity_resolution/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_entity_resolution/models/throttling_exception.py` |
| `InternalServerException` | `amazon_entity_resolution/models/internal_server_exception.py` |

### client.matchingworkflows.get_matching_job2

- **Route**: `GET /matchingworkflows/{workflowName}/jobs/{jobId}`
- **Auth**: `sigv4`
- **Signature**: `def get_matching_job2(workflow_name: str, job_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `workflow_name`, `job_id`
- **Params**: `workflow_name` — path `workflowName` · `job_id` — path `jobId`
- **Returns (parsed)**: `GetMatchingJobOutput`
- **Returns (raw)**: `ApiResult[GetMatchingJobOutput, GetMatchingJob2ErrorBody]`
- **Error**: `GetMatchingJob2ErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetMatchingJobOutput` | `amazon_entity_resolution/models/get_matching_job_output.py` |
| `GetMatchingJob2ErrorBody` | `amazon_entity_resolution/errors/get_matching_job2_error.py` |
| `ValidationException` | `amazon_entity_resolution/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_entity_resolution/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_entity_resolution/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_entity_resolution/models/throttling_exception.py` |
| `InternalServerException` | `amazon_entity_resolution/models/internal_server_exception.py` |

### client.matchingworkflows.get_matching_workflow

- **Route**: `GET /matchingworkflows/{workflowName}`
- **Auth**: `sigv4`
- **Signature**: `def get_matching_workflow(workflow_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `workflow_name`
- **Params**: `workflow_name` — path `workflowName`
- **Returns (parsed)**: `GetMatchingWorkflowOutput`
- **Returns (raw)**: `ApiResult[GetMatchingWorkflowOutput, GetMatchingWorkflowErrorBody]`
- **Error**: `GetMatchingWorkflowErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetMatchingWorkflowOutput` | `amazon_entity_resolution/models/get_matching_workflow_output.py` |
| `GetMatchingWorkflowErrorBody` | `amazon_entity_resolution/errors/get_matching_workflow_error.py` |
| `ValidationException` | `amazon_entity_resolution/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_entity_resolution/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_entity_resolution/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_entity_resolution/models/throttling_exception.py` |
| `InternalServerException` | `amazon_entity_resolution/models/internal_server_exception.py` |

### client.matchingworkflows.list_matching_jobs2

- **Route**: `GET /matchingworkflows/{workflowName}/jobs`
- **Auth**: `sigv4`
- **Signature**: `def list_matching_jobs2(workflow_name: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `workflow_name`
- **Params**: `workflow_name` — path `workflowName` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListMatchingJobsOutput`
- **Returns (raw)**: `ApiResult[ListMatchingJobsOutput, ListMatchingJobs2ErrorBody]`
- **Error**: `ListMatchingJobs2ErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListMatchingJobsOutput` | `amazon_entity_resolution/models/list_matching_jobs_output.py` |
| `ListMatchingJobs2ErrorBody` | `amazon_entity_resolution/errors/list_matching_jobs2_error.py` |
| `ValidationException` | `amazon_entity_resolution/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_entity_resolution/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_entity_resolution/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_entity_resolution/models/throttling_exception.py` |
| `InternalServerException` | `amazon_entity_resolution/models/internal_server_exception.py` |

### client.matchingworkflows.list_matching_workflows

- **Route**: `GET /matchingworkflows`
- **Auth**: `sigv4`
- **Signature**: `def list_matching_workflows(*, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListMatchingWorkflowsOutput`
- **Returns (raw)**: `ApiResult[ListMatchingWorkflowsOutput, ListMatchingWorkflowsErrorBody]`
- **Error**: `ListMatchingWorkflowsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListMatchingWorkflowsOutput` | `amazon_entity_resolution/models/list_matching_workflows_output.py` |
| `ListMatchingWorkflowsErrorBody` | `amazon_entity_resolution/errors/list_matching_workflows_error.py` |
| `ValidationException` | `amazon_entity_resolution/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_entity_resolution/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_entity_resolution/models/throttling_exception.py` |
| `InternalServerException` | `amazon_entity_resolution/models/internal_server_exception.py` |

### client.matchingworkflows.start_matching_job2

- **Route**: `POST /matchingworkflows/{workflowName}/jobs`
- **Auth**: `sigv4`
- **Signature**: `def start_matching_job2(workflow_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `workflow_name`
- **Params**: `workflow_name` — path `workflowName`
- **Returns (parsed)**: `StartMatchingJobOutput`
- **Returns (raw)**: `ApiResult[StartMatchingJobOutput, StartMatchingJob2ErrorBody]`
- **Error**: `StartMatchingJob2ErrorBody` — **Case A (typed)**
- **Error arms**: `ConflictException` [400] · `ExceedsLimitException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StartMatchingJobOutput` | `amazon_entity_resolution/models/start_matching_job_output.py` |
| `StartMatchingJob2ErrorBody` | `amazon_entity_resolution/errors/start_matching_job2_error.py` |
| `ConflictException` | `amazon_entity_resolution/models/conflict_exception.py` |
| `ExceedsLimitException` | `amazon_entity_resolution/models/exceeds_limit_exception.py` |
| `AccessDeniedException` | `amazon_entity_resolution/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_entity_resolution/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_entity_resolution/models/throttling_exception.py` |
| `InternalServerException` | `amazon_entity_resolution/models/internal_server_exception.py` |

### client.matchingworkflows.update_matching_workflow

- **Route**: `PUT /matchingworkflows/{workflowName}`
- **Auth**: `sigv4`
- **Signature**: `def update_matching_workflow(workflow_name: str, *, body: MatchingworkflowsRequestUpdateMatchingWorkflow | MatchingworkflowsRequestUpdateMatchingWorkflowDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `workflow_name`
- **Params**: `workflow_name` — path `workflowName` · `body` — JSON body
- **Returns (parsed)**: `UpdateMatchingWorkflowOutput`
- **Returns (raw)**: `ApiResult[UpdateMatchingWorkflowOutput, UpdateMatchingWorkflowErrorBody]`
- **Error**: `UpdateMatchingWorkflowErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `MatchingworkflowsRequestUpdateMatchingWorkflow` | `amazon_entity_resolution/models/matchingworkflows_request_update_matching_workflow.py` |
| `MatchingworkflowsRequestUpdateMatchingWorkflowDict` | `amazon_entity_resolution/models/matchingworkflows_request_update_matching_workflow.py` |
| `UpdateMatchingWorkflowOutput` | `amazon_entity_resolution/models/update_matching_workflow_output.py` |
| `UpdateMatchingWorkflowErrorBody` | `amazon_entity_resolution/errors/update_matching_workflow_error.py` |
| `ValidationException` | `amazon_entity_resolution/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_entity_resolution/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_entity_resolution/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_entity_resolution/models/throttling_exception.py` |
| `InternalServerException` | `amazon_entity_resolution/models/internal_server_exception.py` |

