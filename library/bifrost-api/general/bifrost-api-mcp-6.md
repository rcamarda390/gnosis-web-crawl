---
title: "MCP: POST /api/mcp/client: request body (cont. 9)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#mcp
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use MCP: POST /api/mcp/client: request body (cont. 9)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-mcp.md
  - by-subject/bifrost-api/general/bifrost-api-mcp-5.md
  - by-subject/bifrost-api/general/bifrost-api-mcp-7.md
---

# MCP

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#mcp · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use MCP: POST /api/mcp/client: request body (cont. 9).

## POST /api/mcp/client: request body (cont. 9)

      - variant 1: string. Bare input form — plain text, env.VAR_NAME, or vault.path/to/secret
      - variant 2: object. Resolved form, as returned by GET responses
  - per_user_discovery: boolean. Per-user auth types only (per_user_oauth, per_user_headers, token_exchange), and not for connection_type "openapi". When true, each caller's tools, prompts and resources are discovered with their own credential when they connect, and the client keeps no admin credential or discovery of its own: the admin's verification only checks the server. Every caller is served their own tools, prompts, resources and resource templates, the MCP gateway (/mcp) included, and a caller who has not connected yet is offered the client's <name>-connect tool. When false or omitted, every caller is served what was discovered with the admin credential.. Default: false
  - user_headers: object, map of string to string. Used only at create time when auth_type is per_user_headers. A sample set of header values the admin supplies so Bifrost can run a one-time upstream verify and discover the tool list. The create call also keeps them as the client's admin discovery credential, as POST /api/mcp/client/{id}/verify-headers does, used only for periodic and on-demand (POST /api/mcp/client/{id}/refresh-tools) tool-list refresh. Keeping them is best effort: if storing the credential fails, the client is still created. Each end-user submits their own values at runtime.
  - connection_string: string, required. HTTP URL (required for HTTP connection type)
- variant 2: any and any and any and any and any and any and any and any and object
  - client_id: string. Unique identifier for the MCP client (optional, auto-generated if not provided)
  - name: string, required. Display name for the MCP client

## POST /api/mcp/client: request body (cont. 10)

  - description: string. One-line summary of what the MCP server is for (for example "Dashboards, alerts, Prometheus and Loki queries"). Models see it in the code mode catalogue. Surrounding whitespace is trimmed, and what is left may be at most 200 characters; more than that, or any control character (newline, carriage return and tab included), is rejected with 400. Omitted or empty means no description.
  - is_code_mode_client: boolean
  - server_type_on_slug: string. Code mode on this client's own /mcp/<slug> endpoint only. "inherit" follows is_code_mode_client, "enabled" turns code mode on there, "disabled" serves the client's tools directly there. /mcp, Virtual MCP endpoints and LLM requests always follow is_code_mode_client.. One of: inherit, enabled, disabled. Default: "inherit"
  - is_ping_available: boolean. Whether the MCP server supports ping for health checks. If true, uses lightweight ping method for health checks. If false, uses listTools method for health checks instead.. Default: true
  - needs_session_stickiness: boolean. HTTP-only. Only meaningful for auth_type "oauth", "headers", or "none" (a server-level connection) — per-user auth types are always per-call regardless of this field. When true, Bifrost holds one persistent upstream connection, reused for every tool call. When false or omitted (the default), a fresh connection is dialed per tool call. Cannot be set to false for connection_type "sse" or "stdio" — both are always sticky.. Default: false
  - tool_sync_interval: integer. Per-client tool-list sync interval in minutes. 0 (or omitted) falls back to the global mcp_tool_sync_interval client config.
  - max_protocol_version: string. Newest MCP protocol version Bifrost offers this server; the server can still negotiate an older one. "auto" uses the newest version Bifrost supports. Omitted or "" follows the global mcp_max_protocol_version. Ignored for openapi servers.. One of: , auto, 2026-07-28, 2025-11-25, 2025-06-18
