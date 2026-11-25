---
title: "Schema Reference: mcp (cont. 1)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/config-json/schema-reference.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Schema Reference: mcp (cont. 1)."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-schema-reference.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-schema-reference-9.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-schema-reference-11.md
---

# Schema Reference

> Source: https://docs.getbifrost.ai/deployment-guides/config-json/schema-reference.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Schema Reference: mcp (cont. 1).

## mcp (cont. 1)

| Field | Type | Description |
| - | - | - |
| name | string | Unique display name |
| client_id | string | Optional stable client identifier (defaults to a generated UUID) |
| connection_type | string | "http", "sse", or "stdio" |
| connection_string | object/string | HTTP/SSE URL or stdio command spec |
| auth_type | string | "none", "headers", "oauth", "per_user_oauth", "per_user_headers", or "token_exchange" (enterprise only — see below) |
| tools_to_execute | array | Allow-list of tool names; ["*"] for all |
| tools_to_auto_execute | array | Subset of tools_to_execute that runs without user confirmation |
| headers | object | Static admin headers (used by headers and as additions on per_user_headers) |
| is_code_mode_client | boolean | Wrap tools as Python code-mode helpers instead of raw tool calls |
| server_type_on_slug | string | Code Mode on this client's own /mcp/<slug> endpoint only: "inherit" (default) follows is_code_mode_client, "enabled" turns Code Mode on there, "disabled" serves the client's tools directly there. /mcp, Virtual MCP endpoints and LLM requests always follow is_code_mode_client. See [Code Mode on a server's own endpoint](https://docs.getbifrost.ai/mcp/code-mode.md#code-mode-on-a-servers-own-endpoint). |
| needs_session_stickiness | boolean | HTTP-only, and only meaningful for oauth/headers/none (per-user auth types are always per-call). true holds one persistent upstream connection reused for every tool call; false/omitted (default) dials fresh per tool call. Cannot be false for connection_type "sse"/"stdio" — both are always sticky. See [Session Stickiness](https://docs.getbifrost.ai/mcp/connecting-to-servers.md#session-stickiness-http-only). |
| is_ping_available | boolean | Default true. Whether the MCP server supports a lightweight ping for health checks; false falls back to a full listTools call instead. |

## mcp (cont. 2)

| Field | Type | Description |
| - | - | - |
| require_public_target | boolean | Server-managed, default false. Set to true when the client was registered over the management API without an admin credential check; every connection to the MCP server (initial, reconnect, per-call) must then resolve to a public address. Once stored as true it is never cleared by the API or by config.json reconciliation; declaring it true here is honored. |
| tool_sync_interval | string \| integer | Per-client tool-list sync interval as a Go duration string in whole seconds (for example "5m" or "90s"), or a legacy non-negative integer in nanoseconds that is a whole number of seconds. "0s"/omitted falls back to the global mcp.tool_sync_interval. |
| max_protocol_version | string | Per-client cap on the MCP protocol version: "auto", "2026-07-28", "2025-11-25", or "2025-06-18". Omitted follows the global mcp.max_protocol_version. |
| prompts_to_expose | array | Prompts served through the MCP gateway, by the server's own name. ["*"] for all, [] for none. Omitted, a new server serves all and an existing one keeps its stored list. See [Resources and Prompts](https://docs.getbifrost.ai/mcp/resources-and-prompts.md). |
| resources_to_expose | array | Resource URIs and URI templates served through the MCP gateway. ["*"] for all, [] for none. Omitted, a new server serves all and an existing one keeps its stored list. |
| tool_execution_timeout | integer | Per-client tool execution timeout in seconds. 0/omitted falls back to the global client.mcp_tool_execution_timeout. |
| allow_by_default | boolean | When true, any caller can use this client without an explicit assignment, with all tools allowed. An explicit assignment for a caller takes precedence for that caller, including an empty tool list. |
| allow_on_all_virtual_keys | boolean | Deprecated alias of allow_by_default, read only when allow_by_default is absent. |
