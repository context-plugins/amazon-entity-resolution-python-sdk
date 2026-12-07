<!-- Generated file — do not edit; regenerated with the SDK. -->

# Jobs — operations

Accessor: `client.jobs` · Source: `amazon_entity_resolution/apis/jobs.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.jobs.get_id_mapping_job

- **Route**: `GET /idmappingworkflows/{workflowName}/jobs/{jobId}`
- **Auth**: `sigv4`
- **Signature**: `def get_id_mapping_job(workflow_name: str, job_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `workflow_name`, `job_id`
- **Params**: `workflow_name` — path `workflowName` · `job_id` — path `jobId`
- **Returns (parsed)**: `GetIdMappingJobOutput`
- **Returns (raw)**: `ApiResult[GetIdMappingJobOutput, GetIdMappingJobErrorBody]`
- **Error**: `GetIdMappingJobErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetIdMappingJobOutput` | `amazon_entity_resolution/models/get_id_mapping_job_output.py` |
| `GetIdMappingJobErrorBody` | `amazon_entity_resolution/errors/get_id_mapping_job_error.py` |
| `ValidationException` | `amazon_entity_resolution/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_entity_resolution/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_entity_resolution/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_entity_resolution/models/throttling_exception.py` |
| `InternalServerException` | `amazon_entity_resolution/models/internal_server_exception.py` |

### client.jobs.get_matching_job

- **Route**: `GET /matchingworkflows/{workflowName}/jobs/{jobId}`
- **Auth**: `sigv4`
- **Signature**: `def get_matching_job(workflow_name: str, job_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `workflow_name`, `job_id`
- **Params**: `workflow_name` — path `workflowName` · `job_id` — path `jobId`
- **Returns (parsed)**: `GetMatchingJobOutput`
- **Returns (raw)**: `ApiResult[GetMatchingJobOutput, GetMatchingJobErrorBody]`
- **Error**: `GetMatchingJobErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetMatchingJobOutput` | `amazon_entity_resolution/models/get_matching_job_output.py` |
| `GetMatchingJobErrorBody` | `amazon_entity_resolution/errors/get_matching_job_error.py` |
| `ValidationException` | `amazon_entity_resolution/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_entity_resolution/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_entity_resolution/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_entity_resolution/models/throttling_exception.py` |
| `InternalServerException` | `amazon_entity_resolution/models/internal_server_exception.py` |

### client.jobs.list_id_mapping_jobs

- **Route**: `GET /idmappingworkflows/{workflowName}/jobs`
- **Auth**: `sigv4`
- **Signature**: `def list_id_mapping_jobs(workflow_name: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `workflow_name`
- **Params**: `workflow_name` — path `workflowName` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListIdMappingJobsOutput`
- **Returns (raw)**: `ApiResult[ListIdMappingJobsOutput, ListIdMappingJobsErrorBody]`
- **Error**: `ListIdMappingJobsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListIdMappingJobsOutput` | `amazon_entity_resolution/models/list_id_mapping_jobs_output.py` |
| `ListIdMappingJobsErrorBody` | `amazon_entity_resolution/errors/list_id_mapping_jobs_error.py` |
| `ValidationException` | `amazon_entity_resolution/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_entity_resolution/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_entity_resolution/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_entity_resolution/models/throttling_exception.py` |
| `InternalServerException` | `amazon_entity_resolution/models/internal_server_exception.py` |

### client.jobs.list_matching_jobs

- **Route**: `GET /matchingworkflows/{workflowName}/jobs`
- **Auth**: `sigv4`
- **Signature**: `def list_matching_jobs(workflow_name: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `workflow_name`
- **Params**: `workflow_name` — path `workflowName` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListMatchingJobsOutput`
- **Returns (raw)**: `ApiResult[ListMatchingJobsOutput, ListMatchingJobsErrorBody]`
- **Error**: `ListMatchingJobsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListMatchingJobsOutput` | `amazon_entity_resolution/models/list_matching_jobs_output.py` |
| `ListMatchingJobsErrorBody` | `amazon_entity_resolution/errors/list_matching_jobs_error.py` |
| `ValidationException` | `amazon_entity_resolution/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_entity_resolution/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_entity_resolution/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_entity_resolution/models/throttling_exception.py` |
| `InternalServerException` | `amazon_entity_resolution/models/internal_server_exception.py` |

### client.jobs.start_id_mapping_job

- **Route**: `POST /idmappingworkflows/{workflowName}/jobs`
- **Auth**: `sigv4`
- **Signature**: `def start_id_mapping_job(workflow_name: str, *, body: IdmappingworkflowsJobsRequest | IdmappingworkflowsJobsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `workflow_name`
- **Params**: `workflow_name` — path `workflowName` · `body` — JSON body
- **Returns (parsed)**: `StartIdMappingJobOutput`
- **Returns (raw)**: `ApiResult[StartIdMappingJobOutput, StartIdMappingJobErrorBody]`
- **Error**: `StartIdMappingJobErrorBody` — **Case A (typed)**
- **Error arms**: `ConflictException` [400] · `ExceedsLimitException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `IdmappingworkflowsJobsRequest` | `amazon_entity_resolution/models/idmappingworkflows_jobs_request.py` |
| `IdmappingworkflowsJobsRequestDict` | `amazon_entity_resolution/models/idmappingworkflows_jobs_request.py` |
| `StartIdMappingJobOutput` | `amazon_entity_resolution/models/start_id_mapping_job_output.py` |
| `StartIdMappingJobErrorBody` | `amazon_entity_resolution/errors/start_id_mapping_job_error.py` |
| `ConflictException` | `amazon_entity_resolution/models/conflict_exception.py` |
| `ExceedsLimitException` | `amazon_entity_resolution/models/exceeds_limit_exception.py` |
| `AccessDeniedException` | `amazon_entity_resolution/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_entity_resolution/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_entity_resolution/models/throttling_exception.py` |
| `InternalServerException` | `amazon_entity_resolution/models/internal_server_exception.py` |

### client.jobs.start_matching_job

- **Route**: `POST /matchingworkflows/{workflowName}/jobs`
- **Auth**: `sigv4`
- **Signature**: `def start_matching_job(workflow_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `workflow_name`
- **Params**: `workflow_name` — path `workflowName`
- **Returns (parsed)**: `StartMatchingJobOutput`
- **Returns (raw)**: `ApiResult[StartMatchingJobOutput, StartMatchingJobErrorBody]`
- **Error**: `StartMatchingJobErrorBody` — **Case A (typed)**
- **Error arms**: `ConflictException` [400] · `ExceedsLimitException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StartMatchingJobOutput` | `amazon_entity_resolution/models/start_matching_job_output.py` |
| `StartMatchingJobErrorBody` | `amazon_entity_resolution/errors/start_matching_job_error.py` |
| `ConflictException` | `amazon_entity_resolution/models/conflict_exception.py` |
| `ExceedsLimitException` | `amazon_entity_resolution/models/exceeds_limit_exception.py` |
| `AccessDeniedException` | `amazon_entity_resolution/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_entity_resolution/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_entity_resolution/models/throttling_exception.py` |
| `InternalServerException` | `amazon_entity_resolution/models/internal_server_exception.py` |

