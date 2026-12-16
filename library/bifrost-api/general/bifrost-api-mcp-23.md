---
title: "MCP: PUT /api/mcp/client/{id}: request body (cont. 5)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#mcp
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use MCP: PUT /api/mcp/client/{id}: request body (cont. 5)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-mcp.md
  - by-subject/bifrost-api/general/bifrost-api-mcp-22.md
  - by-subject/bifrost-api/general/bifrost-api-mcp-24.md
---

# MCP

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#mcp · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use MCP: PUT /api/mcp/client/{id}: request body (cont. 5).

## PUT /api/mcp/client/{id}: request body (cont. 5)

- allow_on_all_virtual_keys: boolean. Deprecated earlier name of allow_by_default, still accepted. allow_by_default decides when both are sent.. Deprecated
- per_user_header_keys: array of string. For per_user_headers clients only. Cannot be set to an empty list. Updating this list flips every existing active per-user credential row to needs_update; callers will be sent back to the submission form on their next tool call to satisfy the new schema. The retained admin discovery credential is flipped the same way; repair it by calling POST /api/mcp/client/{id}/verify-headers with fresh sample values.
- per_user_discovery: boolean. Per-user auth types only, and not for openapi clients. Omitted preserves the stored value. Turning it on deletes the admin credential and the discovery the client keeps; each caller's tools, prompts and resources are then discovered with their own credential. Turning it off deletes every caller's discovery, and the client goes back to pending_verification until an admin verifies it again: through POST /api/mcp/client/{id}/verify-headers, verify-exchange, or, for per_user_oauth, initiate-verification or reauthorize, which sign the admin in on the client's existing OAuth registration so callers keep their sign-ins. For a provider that no longer recognises that registration, reregister registers a new OAuth client first, which needs the OAuth config's registration_url and a provider that accepts the registration (otherwise it answers 400 and changes nothing), and every caller then signs in again. While a client declared in config.json has not completed its first sign-in, reauthorize and reregister answer 400 for it, and initiate-verification runs that first sign-in. While it is on, POST /api/mcp/client/{id}/refresh-tools and POST /api/mcp/client/{id}/reauthorize return 400, as do POST /api/mcp/client/{id}/verify-headers and POST /api/mcp/client/{id}/verify-exchange on a verified client.

## PUT /api/mcp/client/{id}: request body (cont. 6)

- token_exchange: any. For token_exchange clients only. Omitted preserves the stored configuration. A redacted client_id / client_secret round-tripped from a prior GET is resolved back to the stored value rather than overwriting it; any other change re-scopes future exchanges and invalidates cached exchanged tokens for this client.
  - audience: string, required. Resource identifier this server is scoped to at the identity provider (e.g. "api://jira-mcp")
  - use_idp_credentials: boolean. When true, performs the exchange as the SSO login application itself instead of client_id/client_secret below, which are then ignored. Some providers require this: Microsoft Entra ID's on-behalf-of grant only accepts an assertion audienced to the exchanging application, and the SSO login flow always requests a token self-audienced to the SSO application, so a separate exchange application can never receive a usable one.
  - client_id: string. The identity-provider application authorized to perform exchanges for this audience — typically a dedicated registration carrying the token-exchange (or on-behalf-of) grant, separate from the SSO login application. Required unless use_idp_credentials is true. Supports env.VAR_NAME and vault.path references. Redacted in API responses.
  - client_secret: string. Secret for the exchange application; omit for public clients. Ignored when use_idp_credentials is true. Supports env.VAR_NAME and vault.path references. Redacted in API responses.
  - scopes: array of string. Optional scopes to request on the exchanged token. Include "offline_access" (where the identity provider supports it) so the retained admin discovery credential gets a refresh token and stays self-renewing.
