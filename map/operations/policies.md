<!-- Generated file — do not edit; regenerated with the SDK. -->

# Policies — operations

Accessor: `client.policies` · Source: `amazon_entity_resolution/apis/policies.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.policies.add_policy_statement

- **Route**: `POST /policies/{arn}/{statementId}`
- **Auth**: `sigv4`
- **Signature**: `def add_policy_statement(arn: str, statement_id: str, *, body: PoliciesRequest | PoliciesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `arn`, `statement_id`
- **Params**: `arn` — path · `statement_id` — path `statementId` · `body` — JSON body
- **Returns (parsed)**: `AddPolicyStatementOutput`
- **Returns (raw)**: `ApiResult[AddPolicyStatementOutput, AddPolicyStatementErrorBody]`
- **Error**: `AddPolicyStatementErrorBody` — **Case A (typed)**
- **Error arms**: `ConflictException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PoliciesRequest` | `amazon_entity_resolution/models/policies_request.py` |
| `PoliciesRequestDict` | `amazon_entity_resolution/models/policies_request.py` |
| `AddPolicyStatementOutput` | `amazon_entity_resolution/models/add_policy_statement_output.py` |
| `AddPolicyStatementErrorBody` | `amazon_entity_resolution/errors/add_policy_statement_error.py` |
| `ConflictException` | `amazon_entity_resolution/models/conflict_exception.py` |
| `AccessDeniedException` | `amazon_entity_resolution/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_entity_resolution/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_entity_resolution/models/throttling_exception.py` |
| `InternalServerException` | `amazon_entity_resolution/models/internal_server_exception.py` |

### client.policies.delete_policy_statement

- **Route**: `DELETE /policies/{arn}/{statementId}`
- **Auth**: `sigv4`
- **Signature**: `def delete_policy_statement(arn: str, statement_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `arn`, `statement_id`
- **Params**: `arn` — path · `statement_id` — path `statementId`
- **Returns (parsed)**: `DeletePolicyStatementOutput`
- **Returns (raw)**: `ApiResult[DeletePolicyStatementOutput, DeletePolicyStatementErrorBody]`
- **Error**: `DeletePolicyStatementErrorBody` — **Case A (typed)**
- **Error arms**: `ConflictException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeletePolicyStatementOutput` | `amazon_entity_resolution/models/delete_policy_statement_output.py` |
| `DeletePolicyStatementErrorBody` | `amazon_entity_resolution/errors/delete_policy_statement_error.py` |
| `ConflictException` | `amazon_entity_resolution/models/conflict_exception.py` |
| `AccessDeniedException` | `amazon_entity_resolution/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_entity_resolution/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_entity_resolution/models/throttling_exception.py` |
| `InternalServerException` | `amazon_entity_resolution/models/internal_server_exception.py` |

### client.policies.get_policy

- **Route**: `GET /policies/{arn}`
- **Auth**: `sigv4`
- **Signature**: `def get_policy(arn: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `arn`
- **Params**: `arn` — path
- **Returns (parsed)**: `GetPolicyOutput`
- **Returns (raw)**: `ApiResult[GetPolicyOutput, GetPolicyErrorBody]`
- **Error**: `GetPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetPolicyOutput` | `amazon_entity_resolution/models/get_policy_output.py` |
| `GetPolicyErrorBody` | `amazon_entity_resolution/errors/get_policy_error.py` |
| `ValidationException` | `amazon_entity_resolution/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_entity_resolution/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_entity_resolution/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_entity_resolution/models/throttling_exception.py` |
| `InternalServerException` | `amazon_entity_resolution/models/internal_server_exception.py` |

### client.policies.put_policy

- **Route**: `PUT /policies/{arn}`
- **Auth**: `sigv4`
- **Signature**: `def put_policy(arn: str, *, body: PoliciesRequestPutPolicy | PoliciesRequestPutPolicyDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `arn`
- **Params**: `arn` — path · `body` — JSON body
- **Returns (parsed)**: `PutPolicyOutput`
- **Returns (raw)**: `ApiResult[PutPolicyOutput, PutPolicyErrorBody]`
- **Error**: `PutPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `ConflictException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PoliciesRequestPutPolicy` | `amazon_entity_resolution/models/policies_request_put_policy.py` |
| `PoliciesRequestPutPolicyDict` | `amazon_entity_resolution/models/policies_request_put_policy.py` |
| `PutPolicyOutput` | `amazon_entity_resolution/models/put_policy_output.py` |
| `PutPolicyErrorBody` | `amazon_entity_resolution/errors/put_policy_error.py` |
| `ConflictException` | `amazon_entity_resolution/models/conflict_exception.py` |
| `AccessDeniedException` | `amazon_entity_resolution/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_entity_resolution/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_entity_resolution/models/throttling_exception.py` |
| `InternalServerException` | `amazon_entity_resolution/models/internal_server_exception.py` |

