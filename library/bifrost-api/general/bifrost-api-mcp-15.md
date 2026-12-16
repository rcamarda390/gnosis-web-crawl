---
title: "MCP: POST /api/mcp/client: request body (cont. 27)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#mcp
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use MCP: POST /api/mcp/client: request body (cont. 27)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-mcp.md
  - by-subject/bifrost-api/general/bifrost-api-mcp-14.md
  - by-subject/bifrost-api/general/bifrost-api-mcp-16.md
---

# MCP

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#mcp · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use MCP: POST /api/mcp/client: request body (cont. 27).

## POST /api/mcp/client: request body (cont. 27)

  - description: string. One-line summary of what the MCP server is for (for example "Dashboards, alerts, Prometheus and Loki queries"). Models see it in the code mode catalogue. Surrounding whitespace is trimmed, and what is left may be at most 200 characters; more than that, or any control character (newline, carriage return and tab included), is rejected with 400. Omitted or empty means no description.
  - is_code_mode_client: boolean
  - server_type_on_slug: string. Code mode on this client's own /mcp/<slug> endpoint only. "inherit" follows is_code_mode_client, "enabled" turns code mode on there, "disabled" serves the client's tools directly there. /mcp, Virtual MCP endpoints and LLM requests always follow is_code_mode_client.. One of: inherit, enabled, disabled. Default: "inherit"
  - is_ping_available: boolean. Whether the MCP server supports ping for health checks. If true, uses lightweight ping method for health checks. If false, uses listTools method for health checks instead.. Default: true
  - needs_session_stickiness: boolean. HTTP-only. Only meaningful for auth_type "oauth", "headers", or "none" (a server-level connection) — per-user auth types are always per-call regardless of this field. When true, Bifrost holds one persistent upstream connection, reused for every tool call. When false or omitted (the default), a fresh connection is dialed per tool call. Cannot be set to false for connection_type "sse" or "stdio" — both are always sticky.. Default: false
  - tool_sync_interval: integer. Per-client tool-list sync interval in minutes. 0 (or omitted) falls back to the global mcp_tool_sync_interval client config.
  - max_protocol_version: string. Newest MCP protocol version Bifrost offers this server; the server can still negotiate an older one. "auto" uses the newest version Bifrost supports. Omitted or "" follows the global mcp_max_protocol_version. Ignored for openapi servers.. One of: , auto, 2026-07-28, 2025-11-25, 2025-06-18

## POST /api/mcp/client: request body (cont. 28)

  - tool_execution_timeout: integer. Per-client tool execution timeout in seconds. 0 (or omitted) falls back to the global mcp_tool_execution_timeout client config.
  - max_instructions_length: integer. Per-client cap on forwarded instructions, in bytes. 0 (or omitted) falls back to the global mcp_max_instructions_per_client client config. The aggregate across servers is still bounded by mcp_max_instructions_total.
  - allowed_extra_headers: array of string. Allowlist of request-level headers callers may forward to this MCP server at execution time. ["*"] => any header may be forwarded [] or omitted => no extra headers are forwarded ["header1", "header2"] => only the specified headers
  - connection_type: string, required. One of: openapi
  - auth_type: string. The synthesized server has no remote MCP handshake, so only the header-shaped auth types and aws_sigv4 apply. Static headers and per-user headers are forwarded to the upstream API on every call; the document's own security schemes are satisfied from openapi_config.security_credentials. With aws_sigv4 every upstream API request is signed, while spec_url is fetched unsigned. OAuth-flavored and token-exchange auth types are rejected with 400.. One of: none, headers, per_user_headers, aws_sigv4
  - oauth_config_id: string. OAuth config ID for OAuth authentication. Set after OAuth flow is completed. References the oauth_configs table. Only relevant when auth_type is "oauth".
  - headers: object, map of string to string. Custom headers to include in requests. Only used when auth_type is "headers".
  - oauth_config: OAuthConfigRequest. OAuth configuration for an MCP client. Used both when creating a client (initiates the OAuth flow) and when updating one (rotates the stored OAuth config in place; see MCPClientUpdateRequest.oauth_config).
    - (fields of OAuthConfigRequest listed above)
