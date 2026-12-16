---
title: "Providers: GET /api/models/datasheet: responses (cont. 1)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#providers
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Providers: GET /api/models/datasheet: responses (cont. 1)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-providers.md
  - by-subject/bifrost-api/general/bifrost-api-providers-2.md
  - by-subject/bifrost-api/general/bifrost-api-providers-4.md
---

# Providers

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#providers · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Providers: GET /api/models/datasheet: responses (cont. 1).

## GET /api/models/datasheet: responses (cont. 1)

  - drifted_fields: array of string. Patched fields whose upstream value changed since the override was saved, prefixed pricing. or params.
- count: integer
- total_count: integer
- limit: integer
- offset: integer

Response 500: Internal server error. Schema: BifrostError

## GET /api/models/datasheet/entry

Get a datasheet entry

Returns one datasheet entry with its model-parameters record before and after datasheet overrides.

Operation ID: getDatasheetEntry. Auth: ManagementBearerAuth or BasicAuth.

## GET /api/models/datasheet/entry: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| provider | query | yes | string |  |
| model | query | yes | string |  |
| mode | query | no | string | Datasheet mode of the entry, e.g. chat. Every datasheet entry has a mode, so omit it only to read a mode-wide override whose model the datasheet does not list; otherwise the request returns 404 |

## GET /api/models/datasheet/entry: responses

Response 200: Successful response

Content type: application/json. Schema: object and object

## GET /api/models/datasheet/entry: responses (cont. 1)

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
- drifted_fields: array of string. Patched fields whose upstream value changed since the override was saved, prefixed pricing. or params.
- upstream_params: object
- effective_params: object

## GET /api/models/datasheet/entry: responses (cont. 2)

Response 400: Bad request. Schema: BifrostError

Response 404: Resource not found. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

## PUT /api/models/datasheet/overrides

Save a datasheet override

Creates or replaces the datasheet override for a (provider, model, mode) target. Both patches are RFC 7386 JSON merge patches applied on top of the synced datasheet after every sync, so the values survive datasheet updates. Saving re-records the upstream baseline, which clears drift. A body with no patches for a non-custom target removes that target's override and restores the upstream entry.

Operation ID: saveDatasheetOverride. Auth: ManagementBearerAuth or BasicAuth.
