---
title: "Providers"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#providers
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Providers."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-providers-2.md
---

# Providers

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#providers · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Providers.

Provider management endpoints

Operations: 23.

## GET /api/keys

List all keys

Returns a list of all configured API keys across all providers.

Operation ID: listKeys. Auth: ManagementBearerAuth or BasicAuth.

### GET /api/keys: responses

Response 200: Successful response

Content type: application/json. Schema: array of object

- id: integer. Database row ID
- key_id: string. Key UUID, as used in /api/providers/{provider}/keys/{key_id}
- name: string
- provider: string. Provider the key belongs to
- provider_id: integer
- value: one of: string, object. API key value (redacted)
  - variant 1: string. Bare input form — plain text, env.VAR_NAME, or vault.path/to/secret
  - variant 2: object. Resolved form, as returned by GET responses
    - value: string. Resolved value (redacted in GET responses for secret fields)
    - ref: string. Source reference (env.VAR_NAME or vault.path); empty for plain-text values
    - type: string. Source type of the value. One of: plain_text, env, vault
- models: array of string
- blacklisted_models: array of string
- weight: number
- enabled: boolean
- config_hash: string
- status: string
- created_at: string (date-time)
- updated_at: string (date-time)

Response 500: Internal server error. Schema: BifrostError

## GET /api/models

List models

Lists available models with optional filtering by query, provider, or keys.

Operation ID: listModelsManagement. Auth: ManagementBearerAuth or BasicAuth.

### GET /api/models: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| query | query | no | string | Filter models by name (case-insensitive partial match) |
| provider | query | no | string | Filter by specific provider name |
| keys | query | no | array of string | Comma-separated list of key IDs to filter models accessible by those keys |
| limit | query | no | integer | Maximum number of results to return (default 5) Default: 5 |
| offset | query | no | integer | Number of models to skip before applying limit. total counts the matches before offset and limit. Default: 0 |
| unfiltered | query | no | boolean | If true, return the provider's whole catalog, including models filtered out by provider-level restrictions or by what the caller's virtual key or access allows Default: false |
| include_deprecated | query | no | boolean | If true, include deprecated models when query is empty. Without a query they are hidden by default; with a query they are always included, listed after the live models. Default: false |
| decisions | query | no | boolean | If true, return only models that can serve decision requests (/v1/decisions) Default: false |

### GET /api/models: responses

Response 200: Successful response

Content type: application/json. Schema: object
List models response

- models: array of object
  - name: string
  - provider: string
  - accessible_by_keys: array of string
- total: integer

Response 500: Internal server error. Schema: BifrostError

## GET /api/models/base

List base models

Returns a list of base models from the model catalog.

Operation ID: listBaseModels. Auth: ManagementBearerAuth or BasicAuth.

### GET /api/models/base: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| query | query | no | string | Filter models by name |
| limit | query | no | integer | Maximum number of results to return |

### GET /api/models/base: responses

Response 200: Successful response

Content type: application/json. Schema: object

Response 500: Internal server error. Schema: BifrostError
