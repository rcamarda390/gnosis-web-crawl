---
title: "Providers: PUT /api/providers/{provider}: responses (cont. 5)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#providers
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Providers: PUT /api/providers/{provider}: responses (cont. 5)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-providers.md
  - by-subject/bifrost-api/general/bifrost-api-providers-24.md
  - by-subject/bifrost-api/general/bifrost-api-providers-26.md
---

# Providers

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#providers · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Providers: PUT /api/providers/{provider}: responses (cont. 5).

## PUT /api/providers/{provider}: responses (cont. 5)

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

Response 403: network_config.base_url, a proxy URL, a CA certificate, or an absolute request path override was changed, or allow_private_network or insecure_skip_verify was turned on, and dashboard authentication is disabled or unconfigured (the request was not genuinely authenticated)

Response 500: Internal server error. Schema: BifrostError

## DELETE /api/providers/{provider}

Delete a provider

Removes a provider from the configuration.

Operation ID: deleteProvider. Auth: ManagementBearerAuth or BasicAuth.

## DELETE /api/providers/{provider}: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| provider | path | yes | string | Provider name |

## DELETE /api/providers/{provider}: responses

Response 200: Provider deleted successfully

Content type: application/json. Schema: ProviderResponse
Provider configuration response
