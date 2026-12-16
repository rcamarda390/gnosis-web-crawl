---
title: "MCP: POST /api/mcp/client: request body (cont. 3)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#mcp
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use MCP: POST /api/mcp/client: request body (cont. 3)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-mcp.md
  - by-subject/bifrost-api/general/bifrost-api-mcp-2.md
  - by-subject/bifrost-api/general/bifrost-api-mcp-4.md
---

# MCP

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#mcp · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use MCP: POST /api/mcp/client: request body (cont. 3).

## POST /api/mcp/client: request body (cont. 3)

    - client_id: one of: string, object. OAuth client ID. Optional if client supports dynamic client registration (RFC 7591). If not provided, the server_url must be set for OAuth discovery and dynamic registration. Supports env./vault. references.
    - client_secret: one of: string, object. OAuth client secret. Optional for public clients using PKCE or clients obtained via dynamic registration. Supports env./vault. references.
    - authorize_url: string. OAuth authorization endpoint URL. Optional - will be discovered from server_url if not provided.
    - token_url: string. OAuth token endpoint URL. Optional - will be discovered from server_url if not provided.
    - registration_url: string. Dynamic client registration endpoint URL (RFC 7591). Optional - will be discovered from server_url if not provided.
    - scopes: array of string. OAuth scopes requested. Optional - can be discovered from server_url if not provided. Example: ["read", "write"]
    - resource: string. Resource indicator (RFC 8707) sent on authorization and token requests. Optional - identifies the protected MCP resource the token is intended for, when the upstream provider supports resource indicators.
  - tools_to_execute: array of string. Include-only list for tools. ["*"] => all tools are included [] => no tools are included ["tool1", "tool2"] => include only the specified tools
  - tools_to_auto_execute: array of string. List of tools that can be auto-executed without user approval. Must be a subset of tools_to_execute. ["*"] => all executable tools can be auto-executed [] => no tools are auto-executed ["tool1", "tool2"] => only specified tools can be auto-executed
  - prompts_to_expose: array of string, nullable. Prompts (by the server's own name) served through Bifrost's MCP gateway. Omitted, null or ["*"] => all prompts; [] => none.

## POST /api/mcp/client: request body (cont. 4)

  - resources_to_expose: array of string, nullable. Resource URIs and URI templates served through Bifrost's MCP gateway. Omitted, null or ["*"] => all; [] => none.
  - endpoint_slug: string. URL-safe path segment this client is served at (/mcp/<slug>). Derived from the name when omitted; rejected with 400 if no slug can be derived and 409 if it is taken. Immutable after creation.
  - tool_pricing: object, map of string to number (double). Per-tool cost in USD for execution. Key is the tool name, value is the cost per execution.
  - allow_by_default: boolean. When true, this MCP client's tools are available to all virtual keys by default, without requiring an explicit virtual key assignment. An explicit virtual key config always overrides this setting for that key.. Default: false
  - allow_on_all_virtual_keys: boolean. Deprecated earlier name of allow_by_default, still accepted. allow_by_default decides when both are sent.. Deprecated
  - tls_config: object. TLS configuration for HTTP and SSE connections. Not applicable to stdio or inprocess connection types.
    - insecure_skip_verify: boolean. Disable TLS certificate verification. Takes priority over ca_cert_pem when both are set. Use only in development or trusted isolated environments. Not recommended for production.
    - ca_cert_pem: string. PEM-encoded CA certificate to trust for MCP server connections. Use when the MCP server uses a self-signed or private CA certificate. Supports env.VAR_NAME syntax to read the certificate from an environment variable. A value that does not parse as a PEM certificate is refused when the client is created or edited, unless insecure_skip_verify is set.
  - per_user_header_keys: array of string. Required when auth_type is per_user_headers. List of header names each end-user must supply the first time they hit this MCP server. Values are submitted per user via the inline-401 flow — never persisted on the MCP client config.
