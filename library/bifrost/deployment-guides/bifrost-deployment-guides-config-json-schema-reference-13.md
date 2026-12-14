---
title: "Schema Reference: mcp.virtual_mcps (cont. 1)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/config-json/schema-reference.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Schema Reference: mcp.virtual_mcps (cont. 1)."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-schema-reference.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-schema-reference-12.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-schema-reference-14.md
---

# Schema Reference

> Source: https://docs.getbifrost.ai/deployment-guides/config-json/schema-reference.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Schema Reference: mcp.virtual_mcps (cont. 1).

## mcp.virtual_mcps (cont. 1)

> [!NOTE]
>
> mcp.tool_groups is the deprecated former name for this key, kept for backward compatibility. It carries legacy attachment arrays (team_ids, customer_ids, user_ids, provider_names, api_key_ids) and does not expose endpoint_slug. Prefer mcp.virtual_mcps; when both are present, mcp.virtual_mcps wins and mcp.tool_groups is ignored.

## websocket

Optional tuning for the WebSocket gateway (Responses API WebSocket mode, Realtime API). WebSocket is always enabled.

```json theme={null}
{
  "websocket": {
    "max_connections_per_user": 100,
    "transcript_buffer_size": 100,
    "pool": {
      "max_idle_per_key": 50,
      "max_total_connections": 1000,
      "idle_timeout_seconds": 600,
      "max_connection_lifetime_seconds": 7200
    }
  }
}
```

| Field | Default | Description |
| - | - | - |
| max_connections_per_user | 100 | Max concurrent WebSocket connections per user |
| transcript_buffer_size | 100 | Transcript entries buffered for Realtime API mid-session fallback |
| pool.max_idle_per_key | 50 | Max idle upstream connections per provider/key |
| pool.max_total_connections | 1000 | Max total idle upstream connections |
| pool.idle_timeout_seconds | 600 | Evict idle connections after this many seconds |
| pool.max_connection_lifetime_seconds | 7200 | Max lifetime of any upstream connection |

## server

HTTP server settings. Every field is deploy-time only: Bifrost reads them once at startup, so a change needs a restart.

```json theme={null}
{
  "server": {
    "read_buffer_size": 65536,
    "base_path": "/bifrost",
    "body_buffer_pool_limit_bytes": 4194304,
    "plugin_download_private_allowlist": ["artifacts.internal.corp", "10.0.0.0/8"]
  }
}
```

## server (cont. 1)

| Field | Type | Default | Description |
| - | - | - | - |
| read_buffer_size | integer | 65536 | Buffer size in bytes for reading HTTP request headers. Requests whose headers do not fit are rejected with 431. |
| base_path | string | unset (domain root) | URL path prefix Bifrost is served under behind a reverse proxy, for example /bifrost for https://example.com/bifrost/. Nested prefixes such as /tools/llm-gw work. The -base-path flag and the BIFROST_BASE_PATH environment variable take precedence. See [Serving under a path prefix](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-how-to-nginx-reverse-proxy.md). |
| body_buffer_pool_limit_bytes | integer | 4194304 (4 MiB) | Largest request-body buffer a keep-alive connection keeps for reuse. Larger buffers are released after each request; larger bodies are still accepted. 0 keeps every buffer. Also applies to outbound request buffers. |
| plugin_download_private_allowlist | array of strings | unset | Hostnames, IP addresses or CIDR ranges that custom plugin (.so) downloads may reach even when they resolve to a private, loopback, link-local or CGNAT address. Blocked by default to prevent SSRF. Not settable through the plugin API. Every plugin download, .so or .wasm, also needs its host listed in the BIFROST_PLUGIN_URL_ALLOWLIST environment variable: comma separated hosts, .example.com or *.example.com for subdomains, * for any host. It is empty by default, so no plugin is downloaded until you list its host. The list also applies to every redirect. |
| a2a_grpc_base_domain | string | unset | Base domain for the Agent Gateway's shared gRPC listener. Needs a wildcard DNS record for *.<base-domain>. See [Enable gRPC](by-subject/bifrost/features/bifrost-features-agent-gateway-configuration.md). |
