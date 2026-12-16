---
title: "Providers: DELETE /api/providers/{provider}: responses (cont. 7)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#providers
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Providers: DELETE /api/providers/{provider}: responses (cont. 7)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-providers.md
  - by-subject/bifrost-api/general/bifrost-api-providers-28.md
  - by-subject/bifrost-api/general/bifrost-api-providers-30.md
---

# Providers

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#providers · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Providers: DELETE /api/providers/{provider}: responses (cont. 7).

## DELETE /api/providers/{provider}: responses (cont. 7)

- prompt_cache: object. Synthesize prompt-cache breakpoints for requests that carry none. Off by default. Requests that already carry their own cache markers are never modified.
  - auto_inject: boolean. Mark the first cacheable content block, keeping the cached prefix stable across agent turns.
  - ttl: string. Lifetime for injected markers. Omit for the provider default.. One of: 1h
  - cache_control_injection_points: array of object. Target specific messages instead. When set, replaces auto_inject rather than adding to it.
    - location: string. One of: message
    - role: string. One of: system, developer, user, assistant
    - index: integer. Negative values count from the end, so -1 is the last message.
- injected_tools: array of object. MCP tools injected into every chat and responses request served by this provider and executed server side when the model calls them. The client never sees the injected tool call, only the final answer. Names must be unique within a provider.
  - name: string, required. Tool name the model sees.
  - mcp_client_name: string, required. Name of the configured MCP client that provides the tool.
  - tool_name: string, required. Tool name as the MCP server exposes it, without the client prefix.
- provider_status: string. Status of the provider. One of: active, error, deleted
- status: string. Operational status (e.g., list_models_failed)
- description: string. Error/status description
- config_hash: string. Hash of config.json version, used for change detection

Response 400: Bad request. Schema: BifrostError

Response 404: Provider not found. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

## GET /api/providers/{provider}/keys

List keys for a provider

Returns all keys configured for a specific provider.

Operation ID: listProviderKeys. Auth: ManagementBearerAuth or BasicAuth.

## GET /api/providers/{provider}/keys: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| provider | path | yes | string | Provider name |

## GET /api/providers/{provider}/keys: responses

Response 200: Successful response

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
