---
title: "Logging: GET /api/logs/filterdata: responses (cont. 19)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#logging
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Logging: GET /api/logs/filterdata: responses (cont. 19)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-logging.md
  - by-subject/bifrost-api/general/bifrost-api-logging-22.md
  - by-subject/bifrost-api/general/bifrost-api-logging-24.md
---

# Logging

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#logging · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Logging: GET /api/logs/filterdata: responses (cont. 19).

## GET /api/logs/filterdata: responses (cont. 19)

    - id: integer, required
    - virtual_key_id: string, required
    - mcp_client_id: integer, required
    - mcp_client: MCPClientConfig, required. Full MCP client configuration (used in responses)
      - client_id: string. Unique identifier for the MCP client
      - name: string. Display name for the MCP client
      - is_code_mode_client: boolean. Whether this client is available in code mode
      - server_type_on_slug: string. Code mode on this client's own /mcp/<slug> endpoint; "inherit" follows is_code_mode_client. One of: inherit, enabled, disabled
      - connection_type: string. Connection type for MCP client. openapi synthesizes an in-process MCP server from an OpenAPI/Swagger document (see openapi_config): every supported operation becomes a tool whose call is proxied as an HTTP request to the described API.. One of: http, stdio, sse, inprocess, openapi
      - connection_string: string. HTTP or SSE URL (required for HTTP or SSE connections)
      - stdio_config: object. STDIO configuration for MCP client
      - openapi_config: MCPOpenAPIConfig. Configuration of an openapi connection-type client. At least one of spec (inline document text, JSON or YAML) or spec_url supplies the document on create. A spec_url alone is fetched once and stored inline, with spec_url kept as provenance. When both are sent, spec is the document and spec_url is the URL its relative servers resolve against (send the preview's spec and spec_url together for this). Supported documents: Swagger 2.0, OpenAPI 3.0, 3.1 and 3.2. spec_size, spec_hash, spec_title, openapi_version and operation_count are computed by Bifrost and informational on read; spec itself is omitted from client reads (use GET /api/mcp/client/{id}/openapi-spec).
      - tls_config: object. TLS configuration for HTTP and SSE connections.

## GET /api/logs/filterdata: responses (cont. 20)

      - auth_type: string. Authentication type for the MCP connection. One of: none, headers, oauth, per_user_oauth, per_user_headers, token_exchange, client_credentials, aws_sigv4
      - oauth_config_id: string. OAuth config ID for OAuth authentication. References the oauth_configs table. Only set when auth_type is "oauth".
      - headers: object, map of string to string. Custom headers to include in requests. Only used when auth_type is "headers".
      - tools_to_execute: array of string. Include-only list for tools. ["*"] => all tools are included [] => no tools are included ["tool1", "tool2"] => include only the specified tools
      - tools_to_auto_execute: array of string. List of tools that can be auto-executed without user approval. Must be a subset of tools_to_execute. ["*"] => all executable tools can be auto-executed [] => no tools are auto-executed ["tool1", "tool2"] => only specified tools can be auto-executed
      - prompts_to_expose: array of string, nullable. Prompts (by the server's own name) served through Bifrost's MCP gateway. Omitted, null or ["*"] => all prompts; [] => none.
      - resources_to_expose: array of string, nullable. Resource URIs and URI templates served through Bifrost's MCP gateway. Omitted, null or ["*"] => all; [] => none.
      - tool_pricing: object, map of string to number (double). Per-tool cost in USD for execution. Key is the tool name, value is the cost per execution. Example: {"read_file": 0.001, "write_file": 0.002}
      - allow_by_default: boolean. When true, this MCP client's tools are accessible to all virtual keys without requiring explicit per-key assignment. All tools are allowed by default. If a virtual key has an explicit MCP config for this client, that config takes precedence and overrides this behaviour.. Default: false
      - allow_on_all_virtual_keys: boolean. Deprecated earlier name of allow_by_default, returned with the same value.. Deprecated
