---
title: "Schema Reference: `framework`"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/config-json/schema-reference.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Schema Reference: `framework`."
relates_to: ["bifrost-deployment-guides-config-json-schema-reference", "bifrost-deployment-guides-config-json-schema-reference-5", "bifrost-deployment-guides-config-json-schema-reference-7"]
---

# Schema Reference

> Source: https://docs.getbifrost.ai/deployment-guides/config-json/schema-reference.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Schema Reference: `framework`.

## `framework`

Controls model pricing catalog sync and background model discovery:

```json theme={null}
{
  "framework": {
    "pricing": {
      "pricing_url": "https://raw.githubusercontent.com/BerriAI/litellm/main/model_prices_and_context_window.json",
      "pricing_sync_interval": 86400,
      "live_models_sync_interval": 3600
    }
  }
}
```

| Field | Default | Description |
| - | - | - |
| `pricing.pricing_url` | LiteLLM catalog | URL of a model pricing JSON file |
| `pricing.pricing_sync_interval` | `86400` | Sync interval in seconds (minimum: `3600`) |
| `pricing.live_models_sync_interval` | `3600` | How often each provider's model list is re-fetched, in seconds. `0` disables it (minimum when enabled: `60`) |

### Background model discovery

Each provider's model list is fetched at startup and whenever you add, edit, or
delete a key. `live_models_sync_interval` additionally re-fetches it on a timer,
so a model a provider starts serving after the gateway booted becomes routable
without a restart.

Every node runs its own refresh, because the model list is cached in process
memory rather than in the database. Each pass costs two `list models` calls per
enabled key, per provider, so raise the interval if a provider meters that
endpoint. The interval is jittered by ±10% to keep replicas that booted together
from calling every upstream at the same instant.

Set it to `0` to turn the timer off entirely. Model discovery then happens only
at startup and on key edits, and you can trigger it on demand from the
**Providers** page.

***

## `mcp`

Declares the catalog of MCP servers Bifrost connects to. Each entry in `client_configs` is one MCP server.

```json theme={null}
{
  "mcp": {
    "client_configs": [
      {
        "name": "weather",
        "connection_type": "http",
        "connection_string": "https://mcp.example.com/weather",
        "auth_type": "none",
        "tools_to_execute": ["*"]
      }
    ]
  }
}
```

Common fields on each `client_configs` entry:

## `mcp` (cont. 1)

| Field | Type | Description |
| - | - | - |
| `name` | string | Unique display name |
| `client_id` | string | Optional stable client identifier (defaults to a generated UUID) |
| `connection_type` | string | `"http"`, `"sse"`, or `"stdio"` |
| `connection_string` | object/string | HTTP/SSE URL or stdio command spec |
| `auth_type` | string | `"none"`, `"headers"`, `"oauth"`, `"per_user_oauth"`, `"per_user_headers"`, or `"token_exchange"` (enterprise only — see below) |
| `tools_to_execute` | array | Allow-list of tool names; `["*"]` for all |
| `tools_to_auto_execute` | array | Subset of `tools_to_execute` that runs without user confirmation |
| `headers` | object | Static admin headers (used by `headers` and as additions on `per_user_headers`) |
| `is_code_mode_client` | boolean | Wrap tools as Python code-mode helpers instead of raw tool calls |
| `needs_session_stickiness` | boolean | HTTP-only, and only meaningful for `oauth`/`headers`/`none` (per-user auth types are always per-call). `true` holds one persistent upstream connection reused for every tool call; `false`/omitted (default) dials fresh per tool call. Cannot be `false` for `connection_type` `"sse"`/`"stdio"` — both are always sticky. See [Session Stickiness](/mcp/connecting-to-servers#session-stickiness-http-only). |
| `is_ping_available` | boolean | Default `true`. Whether the MCP server supports a lightweight ping for health checks; `false` falls back to a full `listTools` call instead. |
| `tool_sync_interval` | string \| integer | Per-client tool-list sync interval as a Go duration string in whole seconds (for example `"5m"` or `"90s"`), or a legacy non-negative integer in nanoseconds that is a whole number of seconds. `"0s"`/omitted falls back to the global `mcp.tool_sync_interval`. |
| `tool_execution_timeout` | integer | Per-client tool execution timeout in seconds. `0`/omitted falls back to the global `client.mcp_tool_execution_timeout`. |
