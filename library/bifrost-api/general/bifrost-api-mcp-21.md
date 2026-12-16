---
title: "MCP: PUT /api/mcp/client/{id}: request body"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#mcp
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use MCP: PUT /api/mcp/client/{id}: request body."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-mcp.md
  - by-subject/bifrost-api/general/bifrost-api-mcp-20.md
  - by-subject/bifrost-api/general/bifrost-api-mcp-22.md
---

# MCP

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#mcp · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use MCP: PUT /api/mcp/client/{id}: request body.

## PUT /api/mcp/client/{id}: request body

Required: yes.

Content type: application/json. Schema: object
MCP client configuration for updating an existing client (includes tool_pricing). All fields are optional; omitting a field retains its existing value (PATCH semantics). Immutable fields (connection_type, auth_type, connection_string, stdio_config, oauth_config_id) are not accepted here; they cannot be changed after creation.

## PUT /api/mcp/client/{id}: request body (cont. 1)

- openapi_config: MCPOpenAPIConfig. Configuration of an openapi connection-type client. At least one of spec (inline document text, JSON or YAML) or spec_url supplies the document on create. A spec_url alone is fetched once and stored inline, with spec_url kept as provenance. When both are sent, spec is the document and spec_url is the URL its relative servers resolve against (send the preview's spec and spec_url together for this). Supported documents: Swagger 2.0, OpenAPI 3.0, 3.1 and 3.2. spec_size, spec_hash, spec_title, openapi_version and operation_count are computed by Bifrost and informational on read; spec itself is omitted from client reads (use GET /api/mcp/client/{id}/openapi-spec).
  - spec: string. Inline OpenAPI/Swagger document (JSON or YAML text). Write-only.
  - spec_url: string (uri). http(s) URL of the document. Fetched on create when spec is empty; sent with spec, it is the URL relative servers resolve against.
  - base_url: string (uri). Upstream API base URL. Defaults to the document's first server; required when the document declares none or only relative ones.
  - security_credentials: object, map of string to object. Credentials keyed by the document's securitySchemes name.
    - value: string
    - username: string
    - password: string
  - include_deprecated: boolean. Expose operations the document marks deprecated.. Default: false
  - max_response_bytes: integer. Cap on the upstream response body returned to the model (0 = default 64 KiB).
  - spec_size: integer
  - spec_hash: string. SHA-256 of the stored document.
  - spec_title: string
  - openapi_version: string. Detected document version, e.g. "2.0", "3.0.3", "3.1.0", "3.2.0".
  - operation_count: integer. Number of tools synthesized from the document.
- name: string. Display name for the MCP client

## PUT /api/mcp/client/{id}: request body (cont. 2)

- description: string. One-line summary of what the MCP server is for, shown to models in the code mode catalogue. Omitting it keeps the stored description; an empty string clears it. Trimmed and validated as on create (at most 200 characters after trimming, no control characters), otherwise 400.
- is_code_mode_client: boolean. Whether this client is available in code mode
- server_type_on_slug: string. Code mode on this client's own /mcp/<slug> endpoint only. Omit to keep the current value; "inherit" goes back to following is_code_mode_client.. One of: inherit, enabled, disabled
- is_ping_available: boolean. Whether the MCP server supports ping for health checks. If true, uses lightweight ping method for health checks. If false, uses listTools method for health checks instead.
- needs_session_stickiness: boolean. HTTP-only. Only meaningful for auth_type "oauth", "headers", or "none" — per-user auth types are always per-call regardless of this field. When true, Bifrost holds one persistent upstream connection, reused for every tool call. When false, a fresh connection is dialed per tool call. Cannot be set to false for connection_type "sse" or "stdio" — both are always sticky.
- tool_sync_interval: integer. Per-client tool-list sync interval in minutes. 0 falls back to the global mcp_tool_sync_interval client config.
- max_protocol_version: string. Newest MCP protocol version Bifrost offers this server. "" follows the global mcp_max_protocol_version client config; "auto" uses the newest version Bifrost supports. Omitted keeps the current value. A change reconnects the server at the new version.. One of: , auto, 2026-07-28, 2025-11-25, 2025-06-18
- tool_execution_timeout: integer. Per-client tool execution timeout in seconds. 0 falls back to the global mcp_tool_execution_timeout client config.
