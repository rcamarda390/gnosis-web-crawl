---
title: "Configuration: PUT /api/config: request body (cont. 6)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#configuration
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Configuration: PUT /api/config: request body (cont. 6)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-configuration.md
  - by-subject/bifrost-api/general/bifrost-api-configuration-11.md
  - by-subject/bifrost-api/general/bifrost-api-configuration-13.md
---

# Configuration

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#configuration · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Configuration: PUT /api/config: request body (cont. 6).

## PUT /api/config: request body (cont. 6)

  - mcp_max_instructions_per_client: integer. Byte bound on a single MCP server's forwarded instructions. Longer text is truncated on a rune boundary with a notice. 0 uses the built-in default of 4096.. Default: 0
  - mcp_max_instructions_total: integer. Byte bound on the whole forwarded aggregate across every MCP server the caller can see. This rides on every MCP-bearing request that carries tools, so raising it raises per-request tokens. 0 uses the built-in default of 16384.. Default: 0
  - mcp_openapi_max_spec_mb: integer. Size limit, in MiB, on the spec of an openapi MCP client, whether inline, uploaded or fetched from spec_url. Applies to previews, creates, updates and connects. 0 uses the built-in default of 32. Omit the field to keep the stored value. An inline or uploaded spec travels inside the JSON request body, so it is also capped by max_request_body_size_mb (100 by default): uploads larger than about 100 MiB need max_request_body_size_mb raised above the spec size, with headroom for JSON escaping, and a server restart. A request that sends only spec_url is not subject to that cap, since the server fetches the document itself; the dashboard, however, saves a URL import as the inline document its preview fetched, so a URL import larger than max_request_body_size_mb fails there.. Default: 0
  - bifrost_url: one of: string, object. The gateway's public base URL (scheme, host and any base path), as clients reach it through your proxy, at most 512 characters. Required for /v1/mcp: its tool calls take their host and scheme from it, never from the Host the client sent, so the URLs their routes build point here. Unset (or an empty string), the Bifrost MCP does not load and /v1/mcp answers 503. Supports env var syntax and vault refs. Must include server.base_path when Bifrost is mounted under one. Omit the field to keep the stored value.
    - variant 2: object
      - value: string
      - ref: string
      - type: string. One of: plain_text, env, vault

## PUT /api/config: request body (cont. 7)

      - env_var: string
      - from_env: boolean
  - bifrost_mcp_allow_writes: boolean or null. Whether /v1/mcp serves the non-GET /api operations (gateway configuration changes) as tools. Inference, batch and file routes outside /api are served either way. Every call is still authorized by the caller's own credential, and destructive tools carry destructiveHint. Unset or null is true. Omit the field to keep the stored value.. Default: true
  - mcp_oauth_private_allowlist: array of string. Hostnames, IP addresses, or CIDR ranges (no scheme or port) that the MCP OAuth chain (discovery, dynamic client registration, token requests) may reach when they resolve to a loopback or private address. Applies only to MCP clients registered by an authenticated admin or declared in config.json. Link-local and cloud metadata addresses are always refused and cannot be listed. Omit to keep the current list; send [] to clear it. Changing it requires an authenticated admin session.
  - a2a_private_allowlist: array of string. Hosts, IP addresses, or CIDR ranges without a scheme or port that Agent Gateway card discovery, OAuth, and runtime HTTP or gRPC calls may reach when they resolve to private or loopback addresses. Link-local and cloud metadata addresses are always blocked. Applies to agents registered by an authenticated administrator or declared in config.json. Registrations created with dashboard authentication bypassed cannot use private permissions. Omit to keep the current list; send [] to clear it. Changing this setting requires dashboard authentication.
  - mcp_code_mode_limits: object. Limits applied to each code mode (executeToolCode) execution. Omit the object to keep the current limits; send {} to reset every limit to its default. Any field omitted or set to 0 uses its default. There is no limit on concurrent executions.
    - max_source_bytes: integer. Maximum submitted code size in bytes. 0 uses the default of 65536.
