---
title: "Providers: GET /api/providers/{provider}: responses (cont. 7)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#providers
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Providers: GET /api/providers/{provider}: responses (cont. 7)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-providers.md
  - by-subject/bifrost-api/general/bifrost-api-providers-18.md
  - by-subject/bifrost-api/general/bifrost-api-providers-20.md
---

# Providers

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#providers · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Providers: GET /api/providers/{provider}: responses (cont. 7).

## GET /api/providers/{provider}: responses (cont. 7)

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

## PUT /api/providers/{provider}

Update a provider

Updates a provider's configuration. network_config and concurrency_and_buffer_size
are required and always replaced as a whole: send every field, including unchanged
ones, because an omitted field is reset. concurrency and buffer_size must be greater
than 0, and concurrency must not exceed buffer_size (400 otherwise). Every other
field is optional: an omitted field keeps its stored value, and proxy_config,
custom_provider_config, openai_config, prompt_cache or injected_tools sent as null
clears that block. A supplied block replaces the stored one entirely. Keys are
managed via /api/providers/{provider}/keys; a non-empty keys field is rejected with 400.
Changing network_config.base_url, or turning on network_config.allow_private_network
(with or without a base URL), requires a genuinely authenticated admin session - it is
refused with 403 if dashboard authentication is disabled or unconfigured, even though
other management endpoints remain reachable in that state. The same applies to setting
or changing proxy_config.url, proxy_config.ca_cert_pem, network_config.ca_cert_pem, or
an absolute (scheme and host) custom_provider_config.request_path_overrides value, and
to turning on network_config.insecure_skip_verify. Sending the stored values back
unchanged (including redacted placeholders), clearing the base URL, proxy or an
override, path-only overrides, or turning allow_private_network or
insecure_skip_verify off is allowed.

Operation ID: updateProvider. Auth: ManagementBearerAuth or BasicAuth.

## PUT /api/providers/{provider}: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| provider | path | yes | string | Provider name |

## PUT /api/providers/{provider}: request body

Required: yes.

Content type: application/json. Schema: UpdateProviderRequest
Update provider request. Keys are managed separately via /api/providers/{provider}/keys. network_config and concurrency_and_buffer_size are replaced as a whole; other omitted fields keep their stored values, and null clears proxy_config, custom_provider_config, openai_config, prompt_cache and injected_tools.
