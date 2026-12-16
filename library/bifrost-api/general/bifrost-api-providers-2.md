---
title: "Providers: PUT /api/models/catalog"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#providers
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Providers: PUT /api/models/catalog."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-providers.md
  - by-subject/bifrost-api/general/bifrost-api-providers-3.md
---

# Providers

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#providers · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Providers: PUT /api/models/catalog.

## PUT /api/models/catalog

Update model catalog attributes

Batch-updates the additional attributes stored on model catalog (pricing) entries,
keyed by model and provider. Every entry must name a model and provider that already
exist in the catalog; if any is missing, the whole batch is rejected and nothing is
written. An entry with an empty or omitted additional_attributes map clears that
entry's attributes.

Operation ID: upsertModelCatalogEntries. Auth: ManagementBearerAuth or BasicAuth.

### PUT /api/models/catalog: request body

Required: yes.

Content type: application/json. Schema: array of object

- model: string, required
- provider: string, required
- additional_attributes: object, map of string to string. Replaces the stored additional attributes. An empty or omitted map clears them.

### PUT /api/models/catalog: responses

Response 204: Catalog entries updated successfully

Response 400: Bad request. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

## GET /api/models/datasheet

List datasheet entries

Lists the synced model datasheet as the datasheet editor shows it: one entry per (provider, model, mode) with the upstream values, the effective values after datasheet overrides, the overrides that apply, and the patched fields whose upstream value changed since the override was saved. Custom entries and overrides whose model is no longer in the datasheet are included.

Operation ID: listDatasheetEntries. Auth: ManagementBearerAuth or BasicAuth.

## GET /api/models/datasheet: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| query | query | no | string | Case-insensitive substring match on the model name |
| provider | query | no | string | Only entries for this provider |
| overridden_only | query | no | boolean | Only entries with at least one datasheet override |
| limit | query | no | integer | Page size (default 50, maximum 500) |
| offset | query | no | integer |  |

## GET /api/models/datasheet: responses

Response 200: Successful response

Content type: application/json. Schema: object

- entries: array of object
  - provider: string
  - model: string
  - mode: string
  - is_custom: boolean
  - upstream: one of: object, null. Upstream values; null for a custom entry or an override whose model left the datasheet
    - variant 1: object. A datasheet pricing entry (the governance_model_pricing row shape)
      - model: string
      - provider: string
      - mode: string
      - context_length: integer
      - max_input_tokens: integer
      - max_output_tokens: integer
      - is_deprecated: boolean
      - input_cost_per_token: number
      - output_cost_per_token: number
  - effective: one of: object, null. Values after datasheet overrides; null when no row exists
    - variant 1: object. A datasheet pricing entry (the governance_model_pricing row shape)
      - model: string
      - provider: string
      - mode: string
      - context_length: integer
      - max_input_tokens: integer
      - max_output_tokens: integer
      - is_deprecated: boolean
      - input_cost_per_token: number
      - output_cost_per_token: number
  - overrides: array of object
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
