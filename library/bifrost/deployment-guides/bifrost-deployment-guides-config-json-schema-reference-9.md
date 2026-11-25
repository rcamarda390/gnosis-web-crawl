---
title: "Schema Reference: framework"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/config-json/schema-reference.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Schema Reference: framework."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-schema-reference.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-schema-reference-8.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-schema-reference-10.md
---

# Schema Reference

> Source: https://docs.getbifrost.ai/deployment-guides/config-json/schema-reference.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Schema Reference: framework.

## framework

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
| pricing.pricing_url | LiteLLM catalog | URL of a model pricing JSON file |
| pricing.pricing_sync_interval | 86400 | Sync interval in seconds (minimum: 3600) |
| pricing.live_models_sync_interval | 3600 | How often each provider's model list is re-fetched, in seconds. 0 disables it (minimum when enabled: 60) |
| pricing.openapi_url | Unset | OpenAPI spec /v1/mcp builds its tools from: an http(s) URL, or a path relative to the app directory for air-gapped installs (absolute paths and paths leaving it are refused). Unset reads https://getbifrost.ai/openapi-oss.json. Saving a new value rebuilds /v1/mcp from it. If the new spec cannot be loaded, the previous tools stay in service and the new spec is tried again on a later settings save or on restart. A save that also turns off client.bifrost_mcp_allow_writes or clears client.bifrost_url never leaves the previous, broader tools in service: /v1/mcp either serves within the new settings or answers 503 and retries in the background |

## Background model discovery

Each provider's model list is fetched at startup and whenever you add, edit, or
delete a key. live_models_sync_interval additionally re-fetches it on a timer,
so a model a provider starts serving after the gateway booted becomes routable
without a restart.

Every node runs its own refresh, because the model list is cached in process
memory rather than in the database. Each pass costs two list models calls per
enabled key, per provider, so raise the interval if a provider meters that
endpoint. The interval is jittered by ±10% to keep replicas that booted together
from calling every upstream at the same instant.

Set it to 0 to turn the timer off entirely. Model discovery then happens only
at startup and on key edits, and you can trigger it on demand from the
Providers page.

## mcp

Declares the catalog of MCP servers Bifrost connects to. Each entry in client_configs is one MCP server.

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

Global fields on the mcp object:

| Field | Type | Description |
| - | - | - |
| client_configs | array | MCP servers to connect to (fields below) |
| tool_manager_config | object | Tool execution timeout, agent depth, code mode binding level, and auto tool injection. See [Global Tool Manager Settings](https://docs.getbifrost.ai/mcp/connecting-to-servers.md#global-tool-manager-settings). |
| virtual_mcps | array | See mcp.virtual_mcps |
| tool_sync_interval | string \| integer | Global tool-list sync interval as a Go duration string in whole minutes (for example "10m"). "0s"/omitted uses the default of 10 minutes. |
| max_protocol_version | string | Newest MCP protocol version Bifrost offers MCP servers: "auto" (newest supported, currently "2026-07-28"), "2026-07-28", "2025-11-25", or "2025-06-18". Servers can still negotiate an older version. Omitted keeps the stored value: upgraded deployments with existing MCP servers start at "2025-06-18", fresh installs and deployments without a config store at "auto". See [Max Protocol Version](https://docs.getbifrost.ai/mcp/connecting-to-servers.md#max-protocol-version). |

Common fields on each client_configs entry:
