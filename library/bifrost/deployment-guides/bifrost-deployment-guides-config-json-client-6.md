---
title: "Client Configuration: Agent Gateway destination permissions"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/config-json/client.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Client Configuration: Agent Gateway destination permissions."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-client.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-client-5.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-client-7.md
---

# Client Configuration

> Source: https://docs.getbifrost.ai/deployment-guides/config-json/client.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Client Configuration: Agent Gateway destination permissions.

## Agent Gateway destination permissions

| Field | Type | Default | Description |
| - | - | - | - |
| a2a_private_allowlist | array of strings | [] | Private or loopback hosts, IP addresses, or CIDR ranges permitted for agent card discovery, OAuth, and runtime HTTP or gRPC connections. Entries have no scheme, port, or path. Link-local and cloud metadata addresses are always blocked. |

```json theme={null}
{
  "client": {
    "a2a_private_allowlist": ["research.internal", "auth.internal"]
  }
}
```

Changing this setting through the dashboard or API requires dashboard authentication. Agents registered while dashboard authentication is bypassed cannot use these private permissions. Operator declarations in config.json can use them.

Network permission does not authorize runtime calls to another service. Set agents[].credential_origins when the agent card advertises a runtime origin different from the card's origin. Every runtime endpoint needs origin approval, including requests without configured authentication, because callers can supply upstream credential headers. See [Additional agent endpoints](by-subject/bifrost/features/bifrost-features-agent-gateway-authentication.md) for a complete example.

## MCP Agent Settings

| Field | Type | Default | Description |
| - | - | - | - |
| mcp_agent_depth | integer | 10 | Maximum tool-call recursion depth for MCP agent mode |
| mcp_tool_execution_timeout | integer | 30 | Timeout per MCP tool execution in seconds |
| mcp_code_mode_binding_level | string | - | Code mode binding level: "server" or "tool" |
| mcp_tool_sync_interval | integer | 10 | Global tool sync interval in minutes (0 = default of 10 minutes) |
| mcp_disable_auto_tool_inject | boolean | false | When true, MCP tools are not automatically injected into requests |
| mcp_openapi_max_spec_mb | integer | 0 | Size limit in MiB on an [OpenAPI MCP server](by-subject/bifrost/mcp/bifrost-mcp-openapi-servers.md)'s spec, inline or fetched (0 = default of 32, maximum 256) |
| bifrost_url | string or secret reference | Unset | The gateway's public base URL as clients reach it, including any base path. Required for /v1/mcp: its tool calls arrive as if through it, so links their routes build point here. Unset disables it; the client's Host header is never used instead. See [Bifrost MCP server](by-subject/bifrost/features/bifrost-features-bifrost-mcp-server.md) |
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

The max MCP protocol version is set under mcp, not client: use mcp.max_protocol_version. See [Max Protocol Version](by-subject/bifrost/mcp/bifrost-mcp-connecting-to-servers.md).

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
