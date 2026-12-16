---
title: "Configuration: PUT /api/config: request body (cont. 12)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#configuration
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Configuration: PUT /api/config: request body (cont. 12)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-configuration.md
  - by-subject/bifrost-api/general/bifrost-api-configuration-14.md
  - by-subject/bifrost-api/general/bifrost-api-configuration-16.md
---

# Configuration

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#configuration · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Configuration: PUT /api/config: request body (cont. 12).

## PUT /api/config: request body (cont. 12)

  - mcp_server_auth_mode: string. How /mcp authenticates inbound MCP clients. 'headers' (default): VK/api-key/session headers only, discovery disabled. 'both': accepts header credentials and Bifrost-issued JWTs, discovery enabled. 'oauth': Bifrost JWTs only — disables VK/header MCP access.. One of: headers, both, oauth. Default: "headers"
  - oauth2_server_config: object. OAuth2 authorization server settings for /mcp (when mcp_server_auth_mode is 'both' or 'oauth') and for client gateways (oauth2_server_config.gateways, in any mcp_server_auth_mode).
    - issuer_url: one of: string, object. Stable public URL advertised as the OAuth2 AS issuer in discovery documents and the JWT iss claim. A trailing slash is ignored. Required whenever mcp_server_auth_mode is 'both' or 'oauth', or any client gateway is enabled. A config.json that enables one of those modes without it fails validation at startup; a PUT /api/config that does the same is refused with HTTP 400. The issuer is never derived from the request Host header while OAuth is enabled. Supports env var syntax ("env.MY_VAR").
      - variant 1: string. Plain URL or env var reference (e.g. "env.MY_VAR")
    - browser_base_url: one of: string, object. Base URL users' browsers reach Bifrost on, for deployments where MCP clients reach it on a hostname browsers cannot resolve. The authorization_endpoint advertised in discovery, the consent page redirect and client gateway device sign-in pages use it; the issuer, token, registration and JWKS endpoints and token claims stay on issuer_url. Unset, browsers use issuer_url. Must be an absolute http(s) URL with no query, fragment or credentials, and include server.base_path when Bifrost is mounted under one; a trailing slash is ignored. Changing it while dashboard auth is disabled is refused with HTTP 403. Supports env var syntax ("env.MY_VAR").
      - variant 1: string. Plain URL or env var reference (e.g. "env.MY_VAR")

## PUT /api/config: request body (cont. 13)

    - auth_code_ttl: integer. Lifetime of the single-use authorization code in seconds (default 300, max 900 = 15 minutes).. Default: 300
    - access_token_ttl: integer. Lifetime of the issued JWT Bearer token in seconds (default 600).. Default: 600
    - allowed_redirect_uris: array of string (uri). Exact administrator-approved remote callback URIs; remote callbacks are denied unless listed.
    - disable_vk_identity: boolean. Require identity-provider login: virtual-key identity is removed from the consent flow, and existing virtual-key-mode grants are rejected at /mcp and denied on refresh. Only meaningful when mcp_server_auth_mode is 'oauth' and an identity provider is configured. Anonymous session identity is governed separately by enforce_auth_on_inference.. Default: false
    - gateways: object. Client gateways, one block per coding client, each served under <issuer_url>/gateway/<client>. Independent of mcp_server_auth_mode; every enabled gateway requires issuer_url.
      - claude_code: object. Claude Code gateway at <issuer_url>/gateway/claude-code.
- framework_config: object. Framework configuration
  - id: integer. Unique identifier for the framework config
  - pricing_url: string. URL for pricing data
  - pricing_sync_interval: integer (int64). Pricing sync interval in seconds
  - model_parameters_url: string. URL for model parameters data. An empty string resets it to the default.
  - mcp_library_url: string. URL the MCP server library catalog is synced from. Empty falls back to the default.
  - mcp_library_sync_interval: one of: integer, any. MCP library catalog sync interval in seconds. 0 disables background sync (an explicit force-sync still works); otherwise at least 3600.
  - live_models_sync_interval: one of: integer, any. How often each provider's list-models response is re-fetched in the background, in seconds. 0 disables the refresher; otherwise at least 60.
