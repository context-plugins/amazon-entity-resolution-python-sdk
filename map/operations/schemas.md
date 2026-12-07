<!-- Generated file — do not edit; regenerated with the SDK. -->

# Schemas — operations

Accessor: `client.schemas` · Source: `amazon_entity_resolution/apis/schemas.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.schemas.create_schema_mapping

- **Route**: `POST /schemas`
- **Auth**: `sigv4`
- **Signature**: `def create_schema_mapping(*, body: SchemasRequest | SchemasRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateSchemaMappingOutput`
- **Returns (raw)**: `ApiResult[CreateSchemaMappingOutput, CreateSchemaMappingErrorBody]`
- **Error**: `CreateSchemaMappingErrorBody` — **Case A (typed)**
- **Error arms**: `ConflictException` [400] · `ExceedsLimitException` [402] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SchemasRequest` | `amazon_entity_resolution/models/schemas_request.py` |
| `SchemasRequestDict` | `amazon_entity_resolution/models/schemas_request.py` |
| `CreateSchemaMappingOutput` | `amazon_entity_resolution/models/create_schema_mapping_output.py` |
| `CreateSchemaMappingErrorBody` | `amazon_entity_resolution/errors/create_schema_mapping_error.py` |
| `ConflictException` | `amazon_entity_resolution/models/conflict_exception.py` |
| `ExceedsLimitException` | `amazon_entity_resolution/models/exceeds_limit_exception.py` |
| `AccessDeniedException` | `amazon_entity_resolution/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_entity_resolution/models/throttling_exception.py` |
| `InternalServerException` | `amazon_entity_resolution/models/internal_server_exception.py` |

### client.schemas.delete_schema_mapping

- **Route**: `DELETE /schemas/{schemaName}`
- **Auth**: `sigv4`
- **Signature**: `def delete_schema_mapping(schema_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `schema_name`
- **Params**: `schema_name` — path `schemaName`
- **Returns (parsed)**: `DeleteSchemaMappingOutput`
- **Returns (raw)**: `ApiResult[DeleteSchemaMappingOutput, DeleteSchemaMappingErrorBody]`
- **Error**: `DeleteSchemaMappingErrorBody` — **Case A (typed)**
- **Error arms**: `ConflictException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteSchemaMappingOutput` | `amazon_entity_resolution/models/delete_schema_mapping_output.py` |
| `DeleteSchemaMappingErrorBody` | `amazon_entity_resolution/errors/delete_schema_mapping_error.py` |
| `ConflictException` | `amazon_entity_resolution/models/conflict_exception.py` |
| `AccessDeniedException` | `amazon_entity_resolution/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_entity_resolution/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_entity_resolution/models/throttling_exception.py` |
| `InternalServerException` | `amazon_entity_resolution/models/internal_server_exception.py` |

### client.schemas.get_schema_mapping

- **Route**: `GET /schemas/{schemaName}`
- **Auth**: `sigv4`
- **Signature**: `def get_schema_mapping(schema_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `schema_name`
- **Params**: `schema_name` — path `schemaName`
- **Returns (parsed)**: `GetSchemaMappingOutput`
- **Returns (raw)**: `ApiResult[GetSchemaMappingOutput, GetSchemaMappingErrorBody]`
- **Error**: `GetSchemaMappingErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetSchemaMappingOutput` | `amazon_entity_resolution/models/get_schema_mapping_output.py` |
| `GetSchemaMappingErrorBody` | `amazon_entity_resolution/errors/get_schema_mapping_error.py` |
| `ValidationException` | `amazon_entity_resolution/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_entity_resolution/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_entity_resolution/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_entity_resolution/models/throttling_exception.py` |
| `InternalServerException` | `amazon_entity_resolution/models/internal_server_exception.py` |

### client.schemas.list_schema_mappings

- **Route**: `GET /schemas`
- **Auth**: `sigv4`
- **Signature**: `def list_schema_mappings(*, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListSchemaMappingsOutput`
- **Returns (raw)**: `ApiResult[ListSchemaMappingsOutput, ListSchemaMappingsErrorBody]`
- **Error**: `ListSchemaMappingsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListSchemaMappingsOutput` | `amazon_entity_resolution/models/list_schema_mappings_output.py` |
| `ListSchemaMappingsErrorBody` | `amazon_entity_resolution/errors/list_schema_mappings_error.py` |
| `ValidationException` | `amazon_entity_resolution/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_entity_resolution/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_entity_resolution/models/throttling_exception.py` |
| `InternalServerException` | `amazon_entity_resolution/models/internal_server_exception.py` |

### client.schemas.update_schema_mapping

- **Route**: `PUT /schemas/{schemaName}`
- **Auth**: `sigv4`
- **Signature**: `def update_schema_mapping(schema_name: str, *, body: SchemasRequestUpdateSchemaMapping | SchemasRequestUpdateSchemaMappingDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `schema_name`
- **Params**: `schema_name` — path `schemaName` · `body` — JSON body
- **Returns (parsed)**: `UpdateSchemaMappingOutput`
- **Returns (raw)**: `ApiResult[UpdateSchemaMappingOutput, UpdateSchemaMappingErrorBody]`
- **Error**: `UpdateSchemaMappingErrorBody` — **Case A (typed)**
- **Error arms**: `ConflictException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SchemasRequestUpdateSchemaMapping` | `amazon_entity_resolution/models/schemas_request_update_schema_mapping.py` |
| `SchemasRequestUpdateSchemaMappingDict` | `amazon_entity_resolution/models/schemas_request_update_schema_mapping.py` |
| `UpdateSchemaMappingOutput` | `amazon_entity_resolution/models/update_schema_mapping_output.py` |
| `UpdateSchemaMappingErrorBody` | `amazon_entity_resolution/errors/update_schema_mapping_error.py` |
| `ConflictException` | `amazon_entity_resolution/models/conflict_exception.py` |
| `AccessDeniedException` | `amazon_entity_resolution/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_entity_resolution/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_entity_resolution/models/throttling_exception.py` |
| `InternalServerException` | `amazon_entity_resolution/models/internal_server_exception.py` |

