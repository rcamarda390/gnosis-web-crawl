---
title: "Providers: PUT /api/models/datasheet/overrides: request body"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#providers
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Providers: PUT /api/models/datasheet/overrides: request body."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-providers.md
  - by-subject/bifrost-api/general/bifrost-api-providers-3.md
  - by-subject/bifrost-api/general/bifrost-api-providers-5.md
---

# Providers

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#providers · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Providers: PUT /api/models/datasheet/overrides: request body.

## PUT /api/models/datasheet/overrides: request body

Required: yes.

Content type: application/json. Schema: object

- provider: string, required
- model: string, required
- mode: string. Required when is_custom is true
- is_custom: boolean. Default: false
- pricing_patch: object. Keys are datasheet pricing fields; null clears a value, an omitted key keeps upstream
- params_patch: object. Keys are model-parameters fields; provider cannot be patched

## PUT /api/models/datasheet/overrides: responses

Response 200: Override saved, or removed when the body carried no patches

Content type: application/json. Schema: object

- message: string
- override: one of: object, null
  - variant 1: object. A user edit of one datasheet entry, re-applied on top of the synced datasheet after every sync.
    - id: string
    - provider: string
    - model: string
    - mode: string. Datasheet mode; empty applies the pricing patch to every mode of the model
    - is_custom: boolean. The entry is absent from the upstream datasheet
    - pricing_patch: object. RFC 7386 merge patch over the pricing entry (context_length, max_output_tokens, is_deprecated, cost fields, ...)
    - params_patch: object. RFC 7386 merge patch over the model-parameters entry (supports_* flags, reasoning_effort_levels, ...)
    - baseline: object. Upstream value of every patched key when the override was last saved
      - pricing: object
      - params: object
    - config_hash: string. Set when the override came from config.json
    - created_at: string (date-time)
    - updated_at: string (date-time)

Response 400: Bad request. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

## DELETE /api/models/datasheet/overrides/{id}

Delete a datasheet override

Removes a datasheet override, restoring the upstream values it replaced.

Operation ID: deleteDatasheetOverride. Auth: ManagementBearerAuth or BasicAuth.

### DELETE /api/models/datasheet/overrides/{id}: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| id | path | yes | string |  |

### DELETE /api/models/datasheet/overrides/{id}: responses

Response 200: Override deleted

Content type: application/json. Schema: object

- message: string

Response 404: Resource not found. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

## GET /api/models/details

List model details

Lists available models with capability metadata, when available from the model catalog, with optional filtering by query, provider, or keys.

Operation ID: listModelDetailsManagement. Auth: ManagementBearerAuth or BasicAuth.

## GET /api/models/details: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| query | query | no | string | Filter models by name (case-insensitive partial match) |
| provider | query | no | string | Filter by specific provider name |
| keys | query | no | array of string | Comma-separated list of key IDs to filter models accessible by those keys |
| limit | query | no | integer | Maximum number of results to return (default 20) Default: 20 |
| offset | query | no | integer | Number of models to skip before applying limit. total counts the matches before offset and limit. Default: 0 |
| unfiltered | query | no | boolean | If true, return the provider's whole catalog, including models filtered out by provider-level restrictions or by what the caller's virtual key or access allows Default: false |
| decisions | query | no | boolean | If true, return only models that can serve decision requests (/v1/decisions) Default: false |
