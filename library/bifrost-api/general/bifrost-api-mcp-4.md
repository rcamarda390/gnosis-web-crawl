---
title: "MCP: POST /api/mcp/client: request body (cont. 5)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#mcp
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use MCP: POST /api/mcp/client: request body (cont. 5)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-mcp.md
  - by-subject/bifrost-api/general/bifrost-api-mcp-3.md
  - by-subject/bifrost-api/general/bifrost-api-mcp-5.md
---

# MCP

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#mcp · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use MCP: POST /api/mcp/client: request body (cont. 5).

## POST /api/mcp/client: request body (cont. 5)

  - token_exchange: any. Required when creating a client with auth_type "token_exchange". Verification runs automatically as the signed-in admin, exchanging the identity-provider token on the request or, when it carries none, the access token from the admin's own Bifrost sign-in (see POST /api/mcp/client/{id}/verify-exchange). A request with neither, such as one made with an API key, creates the client in pending_verification. There is no sample-token field on this request.
    - audience: string, required. Resource identifier this server is scoped to at the identity provider (e.g. "api://jira-mcp")
    - use_idp_credentials: boolean. When true, performs the exchange as the SSO login application itself instead of client_id/client_secret below, which are then ignored. Some providers require this: Microsoft Entra ID's on-behalf-of grant only accepts an assertion audienced to the exchanging application, and the SSO login flow always requests a token self-audienced to the SSO application, so a separate exchange application can never receive a usable one.
    - client_id: string. The identity-provider application authorized to perform exchanges for this audience — typically a dedicated registration carrying the token-exchange (or on-behalf-of) grant, separate from the SSO login application. Required unless use_idp_credentials is true. Supports env.VAR_NAME and vault.path references. Redacted in API responses.
    - client_secret: string. Secret for the exchange application; omit for public clients. Ignored when use_idp_credentials is true. Supports env.VAR_NAME and vault.path references. Redacted in API responses.
    - scopes: array of string. Optional scopes to request on the exchanged token. Include "offline_access" (where the identity provider supports it) so the retained admin discovery credential gets a refresh token and stays self-renewing.

## POST /api/mcp/client: request body (cont. 6)

    - authorization_server_url: string. Overrides the Authorization Server the exchange request is sent to. Only needed when the audience is registered on a different Authorization Server than the one used for SSO login (e.g. Okta's per-resource Custom Authorization Servers). Leave unset to use the deployment's SSO login issuer, which is correct for providers with a single tenant-wide token endpoint (Entra, Auth0).
  - client_credentials: any and one of: object, object and any and any. Required when creating a client with auth_type "client_credentials". Not accepted for connection_type "stdio" or "openapi".
    - token_url: string. Token endpoint (https; http only on a loopback host). When empty on create or update, it is discovered from the MCP server's OAuth metadata and stored, and the authorization server must advertise the client_credentials grant. Changing it, or clearing it to discover again, requires a masked plain-text client_secret or private_key to be resent; an env. or vault. reference is kept. A token endpoint on a private network must be on the OAuth Private Network Allowlist in MCP Settings (mcp_oauth_private_allowlist); otherwise the save fails.
    - client_id: one of: string, object and one of: string, object, object, required. Bifrost's client ID at the authorization server. Supports env.VAR_NAME and vault.path references. Redacted in API responses.
    - client_secret: one of: string, object. Client secret. Exactly one of client_secret and private_key is required. Supports env.VAR_NAME and vault.path references. Redacted in API responses.
      - variant 1: string. Bare input form — plain text, env.VAR_NAME, or vault.path/to/secret
      - variant 2: object. Resolved form, as returned by GET responses
    - auth_method: string. How client_secret is sent. Empty: HTTP Basic unless the discovered metadata lists only client_secret_post; the stored value is the one chosen. Requires client_secret.. One of: , client_secret_basic, client_secret_post
