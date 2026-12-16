---
title: "MCP: POST /api/mcp/client: request body (cont. 11)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#mcp
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use MCP: POST /api/mcp/client: request body (cont. 11)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-mcp.md
  - by-subject/bifrost-api/general/bifrost-api-mcp-6.md
  - by-subject/bifrost-api/general/bifrost-api-mcp-8.md
---

# MCP

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#mcp · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use MCP: POST /api/mcp/client: request body (cont. 11).

## POST /api/mcp/client: request body (cont. 11)

  - tool_execution_timeout: integer. Per-client tool execution timeout in seconds. 0 (or omitted) falls back to the global mcp_tool_execution_timeout client config.
  - max_instructions_length: integer. Per-client cap on forwarded instructions, in bytes. 0 (or omitted) falls back to the global mcp_max_instructions_per_client client config. The aggregate across servers is still bounded by mcp_max_instructions_total.
  - allowed_extra_headers: array of string. Allowlist of request-level headers callers may forward to this MCP server at execution time. ["*"] => any header may be forwarded [] or omitted => no extra headers are forwarded ["header1", "header2"] => only the specified headers
  - connection_type: string, required. One of: sse
  - auth_type: string. The per-user auth types open a new connection for each call, which an SSE stream does not allow, so SSE takes the shared auth types only.. One of: none, headers, oauth, client_credentials, aws_sigv4
  - oauth_config_id: string. OAuth config ID for OAuth authentication. Set after OAuth flow is completed. References the oauth_configs table. Only relevant when auth_type is "oauth".
  - headers: object, map of string to string. Custom headers to include in requests. Only used when auth_type is "headers".
  - oauth_config: OAuthConfigRequest. OAuth configuration for an MCP client. Used both when creating a client (initiates the OAuth flow) and when updating one (rotates the stored OAuth config in place; see MCPClientUpdateRequest.oauth_config).
    - (fields of OAuthConfigRequest listed above)
  - tools_to_execute: array of string. Include-only list for tools. ["*"] => all tools are included [] => no tools are included ["tool1", "tool2"] => include only the specified tools

## POST /api/mcp/client: request body (cont. 12)

  - tools_to_auto_execute: array of string. List of tools that can be auto-executed without user approval. Must be a subset of tools_to_execute. ["*"] => all executable tools can be auto-executed [] => no tools are auto-executed ["tool1", "tool2"] => only specified tools can be auto-executed
  - prompts_to_expose: array of string, nullable. Prompts (by the server's own name) served through Bifrost's MCP gateway. Omitted, null or ["*"] => all prompts; [] => none.
  - resources_to_expose: array of string, nullable. Resource URIs and URI templates served through Bifrost's MCP gateway. Omitted, null or ["*"] => all; [] => none.
  - endpoint_slug: string. URL-safe path segment this client is served at (/mcp/<slug>). Derived from the name when omitted; rejected with 400 if no slug can be derived and 409 if it is taken. Immutable after creation.
  - tool_pricing: object, map of string to number (double). Per-tool cost in USD for execution. Key is the tool name, value is the cost per execution.
  - allow_by_default: boolean. When true, this MCP client's tools are available to all virtual keys by default, without requiring an explicit virtual key assignment. An explicit virtual key config always overrides this setting for that key.. Default: false
  - allow_on_all_virtual_keys: boolean. Deprecated earlier name of allow_by_default, still accepted. allow_by_default decides when both are sent.. Deprecated
  - tls_config: object. TLS configuration for HTTP and SSE connections. Not applicable to stdio or inprocess connection types.
    - insecure_skip_verify: boolean. Disable TLS certificate verification. Takes priority over ca_cert_pem when both are set. Use only in development or trusted isolated environments. Not recommended for production.
