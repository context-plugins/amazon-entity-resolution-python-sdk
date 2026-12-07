<!-- Generated file — do not edit; regenerated with the SDK. -->

# Idnamespaces — operations

Accessor: `client.idnamespaces` · Source: `amazon_entity_resolution/apis/idnamespaces.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.idnamespaces.create_id_namespace

- **Route**: `POST /idnamespaces`
- **Auth**: `sigv4`
- **Signature**: `def create_id_namespace(*, body: IdnamespacesRequest | IdnamespacesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateIdNamespaceOutput`
- **Returns (raw)**: `ApiResult[CreateIdNamespaceOutput, CreateIdNamespaceErrorBody]`
- **Error**: `CreateIdNamespaceErrorBody` — **Case A (typed)**
- **Error arms**: `ConflictException` [400] · `ExceedsLimitException` [402] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `IdnamespacesRequest` | `amazon_entity_resolution/models/idnamespaces_request.py` |
| `IdnamespacesRequestDict` | `amazon_entity_resolution/models/idnamespaces_request.py` |
| `CreateIdNamespaceOutput` | `amazon_entity_resolution/models/create_id_namespace_output.py` |
| `CreateIdNamespaceErrorBody` | `amazon_entity_resolution/errors/create_id_namespace_error.py` |
| `ConflictException` | `amazon_entity_resolution/models/conflict_exception.py` |
| `ExceedsLimitException` | `amazon_entity_resolution/models/exceeds_limit_exception.py` |
| `AccessDeniedException` | `amazon_entity_resolution/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_entity_resolution/models/throttling_exception.py` |
| `InternalServerException` | `amazon_entity_resolution/models/internal_server_exception.py` |

### client.idnamespaces.delete_id_namespace

- **Route**: `DELETE /idnamespaces/{idNamespaceName}`
- **Auth**: `sigv4`
- **Signature**: `def delete_id_namespace(id_namespace_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_namespace_name`
- **Params**: `id_namespace_name` — path `idNamespaceName`
- **Returns (parsed)**: `DeleteIdNamespaceOutput`
- **Returns (raw)**: `ApiResult[DeleteIdNamespaceOutput, DeleteIdNamespaceErrorBody]`
- **Error**: `DeleteIdNamespaceErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteIdNamespaceOutput` | `amazon_entity_resolution/models/delete_id_namespace_output.py` |
| `DeleteIdNamespaceErrorBody` | `amazon_entity_resolution/errors/delete_id_namespace_error.py` |
| `ValidationException` | `amazon_entity_resolution/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_entity_resolution/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_entity_resolution/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_entity_resolution/models/throttling_exception.py` |
| `InternalServerException` | `amazon_entity_resolution/models/internal_server_exception.py` |

### client.idnamespaces.get_id_namespace

- **Route**: `GET /idnamespaces/{idNamespaceName}`
- **Auth**: `sigv4`
- **Signature**: `def get_id_namespace(id_namespace_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_namespace_name`
- **Params**: `id_namespace_name` — path `idNamespaceName`
- **Returns (parsed)**: `GetIdNamespaceOutput`
- **Returns (raw)**: `ApiResult[GetIdNamespaceOutput, GetIdNamespaceErrorBody]`
- **Error**: `GetIdNamespaceErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetIdNamespaceOutput` | `amazon_entity_resolution/models/get_id_namespace_output.py` |
| `GetIdNamespaceErrorBody` | `amazon_entity_resolution/errors/get_id_namespace_error.py` |
| `ValidationException` | `amazon_entity_resolution/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_entity_resolution/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_entity_resolution/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_entity_resolution/models/throttling_exception.py` |
| `InternalServerException` | `amazon_entity_resolution/models/internal_server_exception.py` |

### client.idnamespaces.list_id_namespaces

- **Route**: `GET /idnamespaces`
- **Auth**: `sigv4`
- **Signature**: `def list_id_namespaces(*, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListIdNamespacesOutput`
- **Returns (raw)**: `ApiResult[ListIdNamespacesOutput, ListIdNamespacesErrorBody]`
- **Error**: `ListIdNamespacesErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListIdNamespacesOutput` | `amazon_entity_resolution/models/list_id_namespaces_output.py` |
| `ListIdNamespacesErrorBody` | `amazon_entity_resolution/errors/list_id_namespaces_error.py` |
| `ValidationException` | `amazon_entity_resolution/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_entity_resolution/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_entity_resolution/models/throttling_exception.py` |
| `InternalServerException` | `amazon_entity_resolution/models/internal_server_exception.py` |

### client.idnamespaces.update_id_namespace

- **Route**: `PUT /idnamespaces/{idNamespaceName}`
- **Auth**: `sigv4`
- **Signature**: `def update_id_namespace(id_namespace_name: str, *, body: IdnamespacesRequestUpdateIdNamespace | IdnamespacesRequestUpdateIdNamespaceDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_namespace_name`
- **Params**: `id_namespace_name` — path `idNamespaceName` · `body` — JSON body
- **Returns (parsed)**: `UpdateIdNamespaceOutput`
- **Returns (raw)**: `ApiResult[UpdateIdNamespaceOutput, UpdateIdNamespaceErrorBody]`
- **Error**: `UpdateIdNamespaceErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `IdnamespacesRequestUpdateIdNamespace` | `amazon_entity_resolution/models/idnamespaces_request_update_id_namespace.py` |
| `IdnamespacesRequestUpdateIdNamespaceDict` | `amazon_entity_resolution/models/idnamespaces_request_update_id_namespace.py` |
| `UpdateIdNamespaceOutput` | `amazon_entity_resolution/models/update_id_namespace_output.py` |
| `UpdateIdNamespaceErrorBody` | `amazon_entity_resolution/errors/update_id_namespace_error.py` |
| `ValidationException` | `amazon_entity_resolution/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_entity_resolution/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_entity_resolution/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_entity_resolution/models/throttling_exception.py` |
| `InternalServerException` | `amazon_entity_resolution/models/internal_server_exception.py` |

