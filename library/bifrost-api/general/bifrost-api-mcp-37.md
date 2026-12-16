---
title: "MCP: GET /api/mcp/clients: responses (cont. 2)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#mcp
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use MCP: GET /api/mcp/clients: responses (cont. 2)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-mcp.md
  - by-subject/bifrost-api/general/bifrost-api-mcp-36.md
  - by-subject/bifrost-api/general/bifrost-api-mcp-38.md
---

# MCP

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#mcp · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use MCP: GET /api/mcp/clients: responses (cont. 2).

## GET /api/mcp/clients: responses (cont. 2)

      - spec_url: string (uri). http(s) URL of the document. Fetched on create when spec is empty; sent with spec, it is the URL relative servers resolve against.
      - base_url: string (uri). Upstream API base URL. Defaults to the document's first server; required when the document declares none or only relative ones.
      - security_credentials: object, map of string to object. Credentials keyed by the document's securitySchemes name.
      - include_deprecated: boolean. Expose operations the document marks deprecated.. Default: false
      - max_response_bytes: integer. Cap on the upstream response body returned to the model (0 = default 64 KiB).
      - spec_size: integer
      - spec_hash: string. SHA-256 of the stored document.
      - spec_title: string
      - openapi_version: string. Detected document version, e.g. "2.0", "3.0.3", "3.1.0", "3.2.0".
      - operation_count: integer. Number of tools synthesized from the document.
    - tls_config: object. TLS configuration for HTTP and SSE connections.
      - insecure_skip_verify: boolean. Disable TLS certificate verification. Development/testing only.
      - ca_cert_pem: string. PEM-encoded CA certificate. Supports env.VAR_NAME syntax for input. Responses return a redacted placeholder rather than the raw PEM value.
    - auth_type: string. Authentication type for the MCP connection. One of: none, headers, oauth, per_user_oauth, per_user_headers, token_exchange, client_credentials, aws_sigv4
    - oauth_config_id: string. OAuth config ID for OAuth authentication. References the oauth_configs table. Only set when auth_type is "oauth".
    - headers: object, map of string to string. Custom headers to include in requests. Only used when auth_type is "headers".
    - tools_to_execute: array of string. Include-only list for tools. ["*"] => all tools are included [] => no tools are included ["tool1", "tool2"] => include only the specified tools

## GET /api/mcp/clients: responses (cont. 3)

    - tools_to_auto_execute: array of string. List of tools that can be auto-executed without user approval. Must be a subset of tools_to_execute. ["*"] => all executable tools can be auto-executed [] => no tools are auto-executed ["tool1", "tool2"] => only specified tools can be auto-executed
    - prompts_to_expose: array of string, nullable. Prompts (by the server's own name) served through Bifrost's MCP gateway. Omitted, null or ["*"] => all prompts; [] => none.
    - resources_to_expose: array of string, nullable. Resource URIs and URI templates served through Bifrost's MCP gateway. Omitted, null or ["*"] => all; [] => none.
    - tool_pricing: object, map of string to number (double). Per-tool cost in USD for execution. Key is the tool name, value is the cost per execution. Example: {"read_file": 0.001, "write_file": 0.002}
    - allow_by_default: boolean. When true, this MCP client's tools are accessible to all virtual keys without requiring explicit per-key assignment. All tools are allowed by default. If a virtual key has an explicit MCP config for this client, that config takes precedence and overrides this behaviour.. Default: false
    - allow_on_all_virtual_keys: boolean. Deprecated earlier name of allow_by_default, returned with the same value.. Deprecated
    - per_user_header_keys: array of string. For per_user_headers clients only. The list of header names each end-user must supply via the inline-401 flow. Header values themselves are stored per-user in a separate table (surfaced on /api/mcp/sessions).
    - token_exchange: any. For token_exchange clients only. client_id and client_secret are redacted in this response.
      - audience: string, required. Resource identifier this server is scoped to at the identity provider (e.g. "api://jira-mcp")
