---
title: "Providers: POST /api/providers/{provider}/keys/{key_id}/refresh-models: responses (cont. 23)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#providers
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Providers: POST /api/providers/{provider}/keys/{key_id}/refresh-models: responses (cont. 23)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-providers.md
  - by-subject/bifrost-api/general/bifrost-api-providers-94.md
  - by-subject/bifrost-api/general/bifrost-api-providers-96.md
---

# Providers

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#providers · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Providers: POST /api/providers/{provider}/keys/{key_id}/refresh-models: responses (cont. 23).

## POST /api/providers/{provider}/keys/{key_id}/refresh-models: responses (cont. 23)

Response 409: A model refresh is already in progress for this provider. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

## POST /api/providers/{provider}/refresh-models

Refresh models for a provider

Re-runs model discovery (list models) across every enabled key of the provider, without
waiting for the periodic sync. Returns the provider's keys with the discovery status
this refresh produced.

Operation ID: refreshProviderModels. Auth: ManagementBearerAuth or BasicAuth.

## POST /api/providers/{provider}/refresh-models: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| provider | path | yes | string | Provider name |

## POST /api/providers/{provider}/refresh-models: responses

Response 200: Models refreshed successfully

Content type: application/json. Schema: ListProviderKeysResponse
Response for listing keys for a provider

- keys: array of Key
  - id: string. Unique identifier for the key
  - name: string. Name of the key
  - value: one of: string, object. API key value (redacted in responses)
    - variant 1: string. Bare input form — plain text, env.VAR_NAME, or vault.path/to/secret
    - variant 2: object. Resolved form, as returned by GET responses
      - value: string. Resolved value (redacted in GET responses for secret fields)
      - ref: string. Source reference (env.VAR_NAME or vault.path); empty for plain-text values
      - type: string. Source type of the value. One of: plain_text, env, vault
  - models: array of string. List of models this key can access (whitelist). ["*"] allows every model. An entry starting with regex: is an RE2 pattern matched case-insensitively against the whole model name; an empty pattern, regex:*, or a pattern that does not compile is rejected with 400. blacklisted_models wins over this list.
  - blacklisted_models: array of string. List of models this key cannot access (blacklist), which wins over models. ["*"] blocks every model. An entry starting with regex: is an RE2 pattern matched case-insensitively against the whole model name; an empty pattern, regex:*, or a pattern that does not compile is rejected with 400.
  - weight: number. Weight for load balancing. A negative weight is rejected with 400. A key with weight 0 is picked only when no other eligible key has a positive weight; when every weight is 0, keys are picked uniformly.
  - aliases: object, map of string to string. Model alias mappings - maps a user-facing model name to a provider-specific identifier (deployment name, inference profile ID, fine-tuned model ID, etc.)
  - azure_key_config: object. Azure-specific key configuration
