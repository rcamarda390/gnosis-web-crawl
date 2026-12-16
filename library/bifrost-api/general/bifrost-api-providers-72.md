---
title: "Providers: PUT /api/providers/{provider}/keys/{key_id}: responses"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#providers
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Providers: PUT /api/providers/{provider}/keys/{key_id}: responses."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-providers.md
  - by-subject/bifrost-api/general/bifrost-api-providers-71.md
  - by-subject/bifrost-api/general/bifrost-api-providers-73.md
---

# Providers

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#providers · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Providers: PUT /api/providers/{provider}/keys/{key_id}: responses.

## PUT /api/providers/{provider}/keys/{key_id}: responses

Response 200: Key updated successfully

Content type: application/json. Schema: Key
API key configuration

- (fields of Key listed above)

Response 400: Bad request. Schema: BifrostError

Response 403: A key endpoint field was set, changed, or removed and dashboard authentication is disabled or unconfigured (the request was not genuinely authenticated)

Response 404: Provider or key not found. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

## DELETE /api/providers/{provider}/keys/{key_id}

Delete a key from a provider

Deletes a key from the specified provider. Returns the deleted key.

Operation ID: deleteProviderKey. Auth: ManagementBearerAuth or BasicAuth.

## DELETE /api/providers/{provider}/keys/{key_id}: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| provider | path | yes | string | Provider name |
| key_id | path | yes | string | Key ID |

## DELETE /api/providers/{provider}/keys/{key_id}: responses

Response 200: Key deleted successfully

Content type: application/json. Schema: Key
API key configuration

## DELETE /api/providers/{provider}/keys/{key_id}: responses (cont. 1)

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
  - endpoint: one of: string, object. A secret-capable value. Serialized as an object with the resolved value plus reference metadata; on input, a bare string is also accepted — plain text, env.VAR_NAME, or vault.path/to/secret (references resolve at runtime and only the reference is persisted).
