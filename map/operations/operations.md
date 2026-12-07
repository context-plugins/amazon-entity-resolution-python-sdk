<!-- Generated file — do not edit; regenerated with the SDK. -->

# Operations — operations

Accessor: `client.operations` · Source: `amazon_entity_resolution/apis/operations.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.operations.batch_delete_unique_id

- **Route**: `DELETE /matchingworkflows/{workflowName}/uniqueids`
- **Auth**: `sigv4`
- **Signature**: `def batch_delete_unique_id(workflow_name: str, unique_ids: list[str], *, input_source: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `workflow_name`, `unique_ids`
- **Params**: `workflow_name` — path `workflowName` · `unique_ids` — header `uniqueIds` · `input_source` — header `inputSource`
- **Returns (parsed)**: `BatchDeleteUniqueIdOutput`
- **Returns (raw)**: `ApiResult[BatchDeleteUniqueIdOutput, BatchDeleteUniqueIdErrorBody]`
- **Error**: `BatchDeleteUniqueIdErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ResourceNotFoundException` [404] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `BatchDeleteUniqueIdOutput` | `amazon_entity_resolution/models/batch_delete_unique_id_output.py` |
| `BatchDeleteUniqueIdErrorBody` | `amazon_entity_resolution/errors/batch_delete_unique_id_error.py` |
| `ValidationException` | `amazon_entity_resolution/models/validation_exception.py` |
| `ResourceNotFoundException` | `amazon_entity_resolution/models/resource_not_found_exception.py` |
| `InternalServerException` | `amazon_entity_resolution/models/internal_server_exception.py` |

### client.operations.generate_match_id

- **Route**: `POST /matchingworkflows/{workflowName}/generateMatches`
- **Auth**: `sigv4`
- **Signature**: `def generate_match_id(workflow_name: str, *, body: MatchingworkflowsGenerateMatchesRequest | MatchingworkflowsGenerateMatchesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `workflow_name`
- **Params**: `workflow_name` — path `workflowName` · `body` — JSON body
- **Returns (parsed)**: `GenerateMatchIdOutput`
- **Returns (raw)**: `ApiResult[GenerateMatchIdOutput, GenerateMatchIdErrorBody]`
- **Error**: `GenerateMatchIdErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `MatchingworkflowsGenerateMatchesRequest` | `amazon_entity_resolution/models/matchingworkflows_generate_matches_request.py` |
| `MatchingworkflowsGenerateMatchesRequestDict` | `amazon_entity_resolution/models/matchingworkflows_generate_matches_request.py` |
| `GenerateMatchIdOutput` | `amazon_entity_resolution/models/generate_match_id_output.py` |
| `GenerateMatchIdErrorBody` | `amazon_entity_resolution/errors/generate_match_id_error.py` |
| `ValidationException` | `amazon_entity_resolution/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_entity_resolution/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_entity_resolution/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_entity_resolution/models/throttling_exception.py` |
| `InternalServerException` | `amazon_entity_resolution/models/internal_server_exception.py` |

### client.operations.get_provider_service

- **Route**: `GET /providerservices/{providerName}/{providerServiceName}`
- **Auth**: `sigv4`
- **Signature**: `def get_provider_service(provider_name: str, provider_service_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `provider_name`, `provider_service_name`
- **Params**: `provider_name` — path `providerName` · `provider_service_name` — path `providerServiceName`
- **Returns (parsed)**: `GetProviderServiceOutput`
- **Returns (raw)**: `ApiResult[GetProviderServiceOutput, GetProviderServiceErrorBody]`
- **Error**: `GetProviderServiceErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetProviderServiceOutput` | `amazon_entity_resolution/models/get_provider_service_output.py` |
| `GetProviderServiceErrorBody` | `amazon_entity_resolution/errors/get_provider_service_error.py` |
| `ValidationException` | `amazon_entity_resolution/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_entity_resolution/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_entity_resolution/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_entity_resolution/models/throttling_exception.py` |
| `InternalServerException` | `amazon_entity_resolution/models/internal_server_exception.py` |

### client.operations.list_provider_services

- **Route**: `GET /providerservices`
- **Auth**: `sigv4`
- **Signature**: `def list_provider_services(*, next_token: str | None = None, max_results: int | None = None, provider_name: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `next_token` — query `nextToken` · `max_results` — query `maxResults` · `provider_name` — query `providerName`
- **Returns (parsed)**: `ListProviderServicesOutput`
- **Returns (raw)**: `ApiResult[ListProviderServicesOutput, ListProviderServicesErrorBody]`
- **Error**: `ListProviderServicesErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListProviderServicesOutput` | `amazon_entity_resolution/models/list_provider_services_output.py` |
| `ListProviderServicesErrorBody` | `amazon_entity_resolution/errors/list_provider_services_error.py` |
| `ValidationException` | `amazon_entity_resolution/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_entity_resolution/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_entity_resolution/models/throttling_exception.py` |
| `InternalServerException` | `amazon_entity_resolution/models/internal_server_exception.py` |

