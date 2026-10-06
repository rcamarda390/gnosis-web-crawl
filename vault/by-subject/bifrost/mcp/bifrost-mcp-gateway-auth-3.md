---
title: "Gateway Authentication: Configuration (cont. 1)"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/gateway-auth.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Gateway Authentication: Configuration (cont. 1)."
relates_to: ["bifrost-mcp-gateway-auth", "bifrost-mcp-gateway-auth-2", "bifrost-mcp-gateway-auth-4"]
---

# Gateway Authentication

> Source: https://docs.getbifrost.ai/mcp/gateway-auth.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Gateway Authentication: Configuration (cont. 1).

## Configuration (cont. 1)

    | Field | Type | Required | Description |
    | - | - | - | - |
    | `mcp_server_auth_mode` | string | No | `headers` (default), `both`, or `oauth`. |
    | `oauth2_server_config.issuer_url` | string | Yes, when mode is `both` or `oauth` | Stable public URL advertised as the issuer in discovery docs and the JWT `iss` claim. Supports `env.MY_VAR` syntax. |
    | `oauth2_server_config.auth_code_ttl` | integer | No | Authorization code lifetime in seconds (default `300`, max `900` = 15 minutes). |
    | `oauth2_server_config.access_token_ttl` | integer | No | Issued JWT lifetime in seconds (default `600`). |
    | `oauth2_server_config.disable_vk_identity` | boolean | No | Require identity-provider login: removes the virtual-key option from consent and cuts off existing vk-mode grants (see [Token Lifetime & Revocation](#token-lifetime--revocation)). Only honored when an identity provider is configured, and only valid when `mcp_server_auth_mode` is `oauth` (400 otherwise). |
  </Tab>
</Tabs>

<Note>
  `oauth2_server_config` only applies when `mcp_server_auth_mode` is `both` or `oauth`. The RSA signing key used for JWTs is generated automatically the first time it's needed — no setup required. It is persisted to the database, so it survives restarts and is shared across all replicas; previously issued tokens stay valid after a restart.
</Note>

<Warning>
  `issuer_url` is required whenever `mcp_server_auth_mode` is `both` or `oauth`, for single-host deployments too: saving a config that turns on discovery without one is rejected. Left to a per-request fallback, the issuer identity would be derived from the unauthenticated request `Host` header on the always-public `/.well-known/` endpoints, so the `issuer`, `token_endpoint`, and `jwks_uri` that MCP clients trust would depend on whatever `Host` value a request carried.
</Warning>

***

## Connecting a Client

With `both` or `oauth` enabled, point the MCP client at Bifrost's `/mcp` URL — for example `https://bifrost.example.com/mcp`. No key needs to be pasted into the client config.

1. The client hits `/mcp`, gets a `401`, and discovers the authorization server.
2. It registers itself and opens a browser to the consent page.
3. The user chooses an identity (virtual key, session, or user).
4. The client receives a token and connects; aggregated tools become available.

When the access token expires, the client uses its refresh token to obtain a new one silently — the browser step happens only once.

***

## Managing Grants

Each completed OAuth connection is a **grant** — a refresh-token lineage Bifrost issued to a client. The **OAuth Grants** page lists them: the client, the bound identity, when the grant was created, and when it was last used, with a **Revoke** action.

<img src="https://mintcdn.com/bifrost/6nZqlee9NE3mBBjD/media/ui-oauth-grants.png?fit=max&auto=format&n=6nZqlee9NE3mBBjD&q=85&s=fa264e6ac8d066c42718fb10002cea6b" alt="OAuth Grants table with revoke action" width="3492" height="2366" data-path="media/ui-oauth-grants.png" />

Revoking a grant stops its refresh token from rotating immediately, so the client can no longer renew access.

The page is backed by `GET /api/oauth2/sessions` (list active grants, filtered and paginated) and `DELETE /api/oauth2/sessions/{id}` (revoke a grant), so the same operations are scriptable.

<Note>
  A revoked grant's current access token is a short-lived JWT that keeps working on `/mcp` until it expires (up to `access_token_ttl`, default `600` seconds). After that the client is fully cut off and must reconnect through the consent flow.

  This is deliberate: a holder of the virtual key or user credentials can always start a new authorized session, so invalidating the access token mid-flight adds little security while costing a per-request lookup. Lower `access_token_ttl` for a tighter window.
</Note>

<Info>
  The **OAuth Grants** page lists credentials Bifrost **issued to clients** for inbound `/mcp` access. This is distinct from [MCP Sessions](./sessions), which tracks per-user credentials Bifrost holds for **upstream** MCP servers.
</Info>

***
