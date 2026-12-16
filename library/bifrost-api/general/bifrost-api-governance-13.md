---
title: "Governance: PUT /api/governance/customers/{customer_id}: responses (cont. 5)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#governance
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Governance: PUT /api/governance/customers/{customer_id}: responses (cont. 5)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-governance.md
  - by-subject/bifrost-api/general/bifrost-api-governance-12.md
  - by-subject/bifrost-api/general/bifrost-api-governance-14.md
---

# Governance

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#governance · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Governance: PUT /api/governance/customers/{customer_id}: responses (cont. 5).

## PUT /api/governance/customers/{customer_id}: responses (cont. 5)

    - config_hash: string or null
    - created_at: string (date-time)
    - updated_at: string (date-time)
  - virtual_keys: array of VirtualKey or null. Virtual keys owned by this customer. Omitted or returned as null by the paginated list endpoint (GET /api/governance/customers with limit/offset/search), which reports virtual_key_count instead; use the single-customer endpoint to retrieve the keys themselves.
    - (fields of VirtualKey listed above)
  - virtual_key_count: integer. Number of virtual keys owned by this customer. Always populated.
  - config_hash: string
  - created_at: string (date-time)
  - updated_at: string (date-time)

Response 400: Bad request. Schema: BifrostError

Response 404: Customer not found. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

## DELETE /api/governance/customers/{customer_id}

Delete customer

Deletes a customer.

Operation ID: deleteCustomer. Auth: ManagementBearerAuth or BasicAuth.

### DELETE /api/governance/customers/{customer_id}: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| customer_id | path | yes | string | Customer ID |

### DELETE /api/governance/customers/{customer_id}: responses

Response 200: Customer deleted successfully

Content type: application/json. Schema: MessageResponse
Simple message response

- message: string

Response 404: Customer not found. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

## GET /api/governance/model-configs

List model limits

Returns a paginated list of model limits with their budget and rate limit settings.

Operation ID: listModelConfigs. Auth: ManagementBearerAuth or BasicAuth.

## GET /api/governance/model-configs: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| limit | query | no | integer | Page size, 0 to 100 (default 25). Values above 100 are clamped to 100 without an error, and 0 uses the default, so read limit back from the response. Page with offset until offset >= total_count. Without limit, offset, search, scope, scope_id or provider, every model limit is returned. With from_memory=true the 100 cap does not apply and an omitted limit returns every match. Default: 25 |
| offset | query | no | integer | Number of results to skip (for pagination) Default: 0 |
| search | query | no | string | Case-insensitive filter by model name |
| scope | query | no | string | Comma-separated scopes to filter by. project, access_profile and the legacy user are Enterprise only. |
| scope_id | query | no | string | Filter to one scope target, for example a project id. Pair it with scope. |
| provider | query | no | string | Filter by provider name |
| from_memory | query | no | boolean | If true, returns data from in-memory cache (faster, may lag DB by one poll cycle) Default: false |

## GET /api/governance/model-configs: responses

Response 200: Successful response

Content type: application/json. Schema: ListModelConfigsResponse
Response containing list of model configs
