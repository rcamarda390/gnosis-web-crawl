---
title: "Client Configuration: MCP Agent Settings"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/config-json/client.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Client Configuration: MCP Agent Settings."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-client.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-client-5.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-client-7.md
---

# Client Configuration

> Source: https://docs.getbifrost.ai/deployment-guides/config-json/client.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Client Configuration: MCP Agent Settings.

## MCP Agent Settings

| Field | Type | Default | Description |
| - | - | - | - |
| mcp_agent_depth | integer | 10 | Maximum tool-call recursion depth for MCP agent mode |
| mcp_tool_execution_timeout | integer | 30 | Timeout per MCP tool execution in seconds |
| mcp_code_mode_binding_level | string | - | Code mode binding level: "server" or "tool" |
| mcp_tool_sync_interval | integer | 10 | Global tool sync interval in minutes (0 = default of 10 minutes) |
| mcp_disable_auto_tool_inject | boolean | false | When true, MCP tools are not automatically injected into requests |
| mcp_openapi_max_spec_mb | integer | 0 | Size limit in MiB on an [OpenAPI MCP server](https://docs.getbifrost.ai/mcp/openapi-servers.md)'s spec, inline or fetched (0 = default of 32, maximum 256) |
| bifrost_url | string or secret reference | Unset | The gateway's public base URL as clients reach it, including any base path. Required for /v1/mcp: its tool calls arrive as if through it, so links their routes build point here. Unset disables it; the client's Host header is never used instead. See [Bifrost MCP server](https://docs.getbifrost.ai/features/bifrost-mcp-server.md) |
| bifrost_mcp_allow_writes | boolean | true | Whether /v1/mcp serves the non-GET /api operations (gateway configuration changes) as tools. Inference, batch and file routes are served either way |

```json theme={null}
{
  "client": {
    "mcp_agent_depth": 15,
    "mcp_tool_execution_timeout": 60,
    "mcp_tool_sync_interval": 10
  }
}
```

The max MCP protocol version is set under mcp, not client: use mcp.max_protocol_version. See [Max Protocol Version](https://docs.getbifrost.ai/mcp/connecting-to-servers.md#max-protocol-version).

## Async Jobs

| Field | Type | Default | Description |
| - | - | - | - |
| async_job_result_ttl | integer | 3600 | TTL (seconds) for async job results |
| disable_db_pings_in_health | boolean | false | Exclude database connectivity from /health endpoint checks |

## Prometheus Labels

Add custom labels to every Prometheus metric emitted by Bifrost:

```json theme={null}
{
  "client": {
    "prometheus_labels": ["environment=production", "region=us-east-1"]
  }
}
```

## Authentication

governance.auth_config protects the Bifrost dashboard and management API with username/password auth.

| Field | Type | Default | Description |
| - | - | - | - |
| is_enabled | boolean | false | Enable username/password auth |
| admin_username | string | - | Admin username |
| admin_password | string | - | Admin password (use env. reference) |
| disable_auth_on_inference | boolean | false | Skip auth check on /v1/* inference routes |

```json theme={null}
{
  "governance": {
    "auth_config": {
      "is_enabled": true,
      "admin_username": "env.BIFROST_ADMIN_USERNAME",
      "admin_password": "env.BIFROST_ADMIN_PASSWORD",
      "disable_auth_on_inference": false
    }
  }
}
```

> [!NOTE]
>
> A top-level auth_config is also accepted for backwards compatibility, but governance.auth_config is the preferred location.

## Encryption Key

```json theme={null}
{
  "encryption_key": "env.BIFROST_ENCRYPTION_KEY"
}
```

| Notes |
| - |
| Accepts any string; Bifrost derives a 32-byte AES-256 key using Argon2id |
| Can also be set via the BIFROST_ENCRYPTION_KEY environment variable |
| Once set and the database is populated, the key cannot be changed without clearing the database |
| Omitting the key stores data in plain text - not recommended for production |
