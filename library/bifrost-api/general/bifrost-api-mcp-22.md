---
title: "MCP: PUT /api/mcp/client/{id}: request body (cont. 3)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#mcp
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use MCP: PUT /api/mcp/client/{id}: request body (cont. 3)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-mcp.md
  - by-subject/bifrost-api/general/bifrost-api-mcp-21.md
  - by-subject/bifrost-api/general/bifrost-api-mcp-23.md
---

# MCP

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#mcp · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use MCP: PUT /api/mcp/client/{id}: request body (cont. 3).

## PUT /api/mcp/client/{id}: request body (cont. 3)

- max_instructions_length: integer. Per-client cap on forwarded instructions, in bytes. 0 falls back to the global mcp_max_instructions_per_client client config. The aggregate across servers is still bounded by mcp_max_instructions_total.
- headers: object, map of string to string. Custom headers to include in requests. Only used when auth_type is "headers" or "aws_sigv4". Supports env./vault. references. On aws_sigv4 clients they are sent with each signed request (headers that change in transit are not covered by the signature); Authorization and X-Amz-* names are refused with 400, here and in allowed_extra_headers. Values echoed back redacted from a GET response are recognized and preserve the stored value, so a fetch-modify-put round trip is safe.
- allowed_extra_headers: array of string. Allowlist of request-level headers callers may forward to this MCP server at execution time. ["*"] => any header may be forwarded [] => no extra headers are forwarded ["header1", "header2"] => only the specified headers
- oauth_config: OAuthConfigRequest. OAuth configuration for an MCP client. Used both when creating a client (initiates the OAuth flow) and when updating one (rotates the stored OAuth config in place; see MCPClientUpdateRequest.oauth_config).
  - client_id: one of: string, object. OAuth client ID. Optional if client supports dynamic client registration (RFC 7591). If not provided, the server_url must be set for OAuth discovery and dynamic registration. Supports env./vault. references.
  - client_secret: one of: string, object. OAuth client secret. Optional for public clients using PKCE or clients obtained via dynamic registration. Supports env./vault. references.
  - authorize_url: string. OAuth authorization endpoint URL. Optional - will be discovered from server_url if not provided.
  - token_url: string. OAuth token endpoint URL. Optional - will be discovered from server_url if not provided.

## PUT /api/mcp/client/{id}: request body (cont. 4)

  - registration_url: string. Dynamic client registration endpoint URL (RFC 7591). Optional - will be discovered from server_url if not provided.
  - scopes: array of string. OAuth scopes requested. Optional - can be discovered from server_url if not provided. Example: ["read", "write"]
  - resource: string. Resource indicator (RFC 8707) sent on authorization and token requests. Optional - identifies the protected MCP resource the token is intended for, when the upstream provider supports resource indicators.
- tools_to_execute: array of string. Include-only list for tools. ["*"] => all tools are included [] => no tools are included ["tool1", "tool2"] => include only the specified tools
- tools_to_auto_execute: array of string. List of tools that can be auto-executed without user approval. Must be a subset of tools_to_execute. ["*"] => all executable tools can be auto-executed [] => no tools are auto-executed ["tool1", "tool2"] => only specified tools can be auto-executed
- prompts_to_expose: array of string, nullable. Prompts (by the server's own name) served through Bifrost's MCP gateway. Omitted or null keeps the current list; ["*"] => all prompts; [] => none.
- resources_to_expose: array of string, nullable. Resource URIs and URI templates served through Bifrost's MCP gateway. Omitted or null keeps the current list; ["*"] => all; [] => none.
- tool_pricing: object, map of string to number (double). Per-tool cost in USD for execution. Key is the tool name, value is the cost per execution. Example: {"read_file": 0.001, "write_file": 0.002} Note: Only available when updating an existing client after tools have been fetched.
- allow_by_default: boolean. When true, this MCP client's tools are accessible to all virtual keys without requiring explicit per-key assignment. All tools are allowed by default. If a virtual key has an explicit MCP config for this client, that config takes precedence and overrides this behaviour. Omit to keep the current value.
