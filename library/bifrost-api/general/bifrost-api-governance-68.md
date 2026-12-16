---
title: "Governance: POST /api/governance/virtual-keys/rotate: responses (cont. 4)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#governance
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Governance: POST /api/governance/virtual-keys/rotate: responses (cont. 4)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-governance.md
  - by-subject/bifrost-api/general/bifrost-api-governance-67.md
  - by-subject/bifrost-api/general/bifrost-api-governance-69.md
---

# Governance

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#governance · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Governance: POST /api/governance/virtual-keys/rotate: responses (cont. 4).

## POST /api/governance/virtual-keys/rotate: responses (cont. 4)

      - connection_string: string. HTTP or SSE URL (required for HTTP or SSE connections)
      - stdio_config: object. STDIO configuration for MCP client
      - openapi_config: MCPOpenAPIConfig. Configuration of an openapi connection-type client. At least one of spec (inline document text, JSON or YAML) or spec_url supplies the document on create. A spec_url alone is fetched once and stored inline, with spec_url kept as provenance. When both are sent, spec is the document and spec_url is the URL its relative servers resolve against (send the preview's spec and spec_url together for this). Supported documents: Swagger 2.0, OpenAPI 3.0, 3.1 and 3.2. spec_size, spec_hash, spec_title, openapi_version and operation_count are computed by Bifrost and informational on read; spec itself is omitted from client reads (use GET /api/mcp/client/{id}/openapi-spec).
      - tls_config: object. TLS configuration for HTTP and SSE connections.
      - auth_type: string. Authentication type for the MCP connection. One of: none, headers, oauth, per_user_oauth, per_user_headers, token_exchange, client_credentials, aws_sigv4
      - oauth_config_id: string. OAuth config ID for OAuth authentication. References the oauth_configs table. Only set when auth_type is "oauth".
      - headers: object, map of string to string. Custom headers to include in requests. Only used when auth_type is "headers".
      - tools_to_execute: array of string. Include-only list for tools. ["*"] => all tools are included [] => no tools are included ["tool1", "tool2"] => include only the specified tools
      - tools_to_auto_execute: array of string. List of tools that can be auto-executed without user approval. Must be a subset of tools_to_execute. ["*"] => all executable tools can be auto-executed [] => no tools are auto-executed ["tool1", "tool2"] => only specified tools can be auto-executed

## POST /api/governance/virtual-keys/rotate: responses (cont. 5)

      - prompts_to_expose: array of string, nullable. Prompts (by the server's own name) served through Bifrost's MCP gateway. Omitted, null or ["*"] => all prompts; [] => none.
      - resources_to_expose: array of string, nullable. Resource URIs and URI templates served through Bifrost's MCP gateway. Omitted, null or ["*"] => all; [] => none.
      - tool_pricing: object, map of string to number (double). Per-tool cost in USD for execution. Key is the tool name, value is the cost per execution. Example: {"read_file": 0.001, "write_file": 0.002}
      - allow_by_default: boolean. When true, this MCP client's tools are accessible to all virtual keys without requiring explicit per-key assignment. All tools are allowed by default. If a virtual key has an explicit MCP config for this client, that config takes precedence and overrides this behaviour.. Default: false
      - allow_on_all_virtual_keys: boolean. Deprecated earlier name of allow_by_default, returned with the same value.. Deprecated
      - per_user_header_keys: array of string. For per_user_headers clients only. The list of header names each end-user must supply via the inline-401 flow. Header values themselves are stored per-user in a separate table (surfaced on /api/mcp/sessions).
      - token_exchange: any. For token_exchange clients only. client_id and client_secret are redacted in this response.
      - client_credentials: any and one of: object, object and any and any. For client_credentials clients only, including the token_url, auth_method and signing_algorithm chosen on save. client_id, client_secret and private_key are redacted in this response.
      - aws_sigv4: any. For aws_sigv4 clients only. external_id is always redacted in this response. region, role_arn and session_name are redacted when held in an env or vault reference and otherwise returned as set.
