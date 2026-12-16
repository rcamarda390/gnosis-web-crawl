---
title: "Governance: POST /api/governance/virtual-keys/{vk_id}/rotate: responses (cont. 4)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#governance
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Governance: POST /api/governance/virtual-keys/{vk_id}/rotate: responses (cont. 4)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-governance.md
  - by-subject/bifrost-api/general/bifrost-api-governance-86.md
  - by-subject/bifrost-api/general/bifrost-api-governance-88.md
---

# Governance

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#governance · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Governance: POST /api/governance/virtual-keys/{vk_id}/rotate: responses (cont. 4).

## POST /api/governance/virtual-keys/{vk_id}/rotate: responses (cont. 4)

      - enabled: boolean or null. Default: true
      - use_for_batch_api: boolean or null. Default: false
      - created_at: string (date-time)
      - updated_at: string (date-time)
      - config_hash: string or null
      - azure_endpoint: one of: one of: string, object, null
      - azure_client_id: one of: one of: string, object, null
      - azure_client_secret: one of: one of: string, object, null
      - azure_tenant_id: one of: one of: string, object, null
      - vertex_project_id: one of: one of: string, object, null
      - vertex_project_number: one of: one of: string, object, null
      - vertex_region: one of: one of: string, object, null
      - vertex_auth_credentials: one of: one of: string, object, null
      - bedrock_access_key: one of: one of: string, object, null
      - bedrock_secret_key: one of: one of: string, object, null
      - bedrock_session_token: one of: one of: string, object, null
      - bedrock_region: one of: one of: string, object, null
      - bedrock_arn: one of: one of: string, object, null
  - mcp_configs: array of VirtualKeyMCPConfig, required
    - id: integer, required
    - virtual_key_id: string, required
    - mcp_client_id: integer, required
    - mcp_client: MCPClientConfig, required. Full MCP client configuration (used in responses)
      - client_id: string. Unique identifier for the MCP client
      - name: string. Display name for the MCP client
      - is_code_mode_client: boolean. Whether this client is available in code mode
      - server_type_on_slug: string. Code mode on this client's own /mcp/<slug> endpoint; "inherit" follows is_code_mode_client. One of: inherit, enabled, disabled
      - connection_type: string. Connection type for MCP client. openapi synthesizes an in-process MCP server from an OpenAPI/Swagger document (see openapi_config): every supported operation becomes a tool whose call is proxied as an HTTP request to the described API.. One of: http, stdio, sse, inprocess, openapi

## POST /api/governance/virtual-keys/{vk_id}/rotate: responses (cont. 5)

      - connection_string: string. HTTP or SSE URL (required for HTTP or SSE connections)
      - stdio_config: object. STDIO configuration for MCP client
      - openapi_config: MCPOpenAPIConfig. Configuration of an openapi connection-type client. At least one of spec (inline document text, JSON or YAML) or spec_url supplies the document on create. A spec_url alone is fetched once and stored inline, with spec_url kept as provenance. When both are sent, spec is the document and spec_url is the URL its relative servers resolve against (send the preview's spec and spec_url together for this). Supported documents: Swagger 2.0, OpenAPI 3.0, 3.1 and 3.2. spec_size, spec_hash, spec_title, openapi_version and operation_count are computed by Bifrost and informational on read; spec itself is omitted from client reads (use GET /api/mcp/client/{id}/openapi-spec).
      - tls_config: object. TLS configuration for HTTP and SSE connections.
      - auth_type: string. Authentication type for the MCP connection. One of: none, headers, oauth, per_user_oauth, per_user_headers, token_exchange, client_credentials, aws_sigv4
      - oauth_config_id: string. OAuth config ID for OAuth authentication. References the oauth_configs table. Only set when auth_type is "oauth".
      - headers: object, map of string to string. Custom headers to include in requests. Only used when auth_type is "headers".
      - tools_to_execute: array of string. Include-only list for tools. ["*"] => all tools are included [] => no tools are included ["tool1", "tool2"] => include only the specified tools
      - tools_to_auto_execute: array of string. List of tools that can be auto-executed without user approval. Must be a subset of tools_to_execute. ["*"] => all executable tools can be auto-executed [] => no tools are auto-executed ["tool1", "tool2"] => only specified tools can be auto-executed
