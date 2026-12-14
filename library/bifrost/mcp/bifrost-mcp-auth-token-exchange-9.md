---
title: "Token Exchange (On-Behalf-Of): Configuration reference"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/auth/token-exchange.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Token Exchange (On-Behalf-Of): Configuration reference."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-auth-token-exchange.md
  - by-subject/bifrost/mcp/bifrost-mcp-auth-token-exchange-8.md
---

# Token Exchange (On-Behalf-Of)

> Source: https://docs.getbifrost.ai/mcp/auth/token-exchange.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Token Exchange (On-Behalf-Of): Configuration reference.

## Configuration reference

```json theme={null}
{
  "auth_type": "token_exchange",
  "token_exchange": {
    "audience": "api://jira-mcp",
    "use_idp_credentials": false,
    "client_id": "***REDACTED***",
    "client_secret": "***REDACTED***",
    "authorization_server_url": "https://your-domain.okta.com/oauth2/your-auth-server-id",
    "scopes": ["jira.read", "jira.write", "offline_access"]
  }
}
```

| Field | Type | Required | Description |
| - | - | - | - |
| audience | string | Yes | Resource identifier this server is scoped to at the identity provider. For Microsoft Entra ID, this is the resource app's Application (client) ID — a bare GUID, not its api://... Application ID URI. |
| use_idp_credentials | boolean | No (default false) | When true, performs the exchange as the SSO login application itself instead of client_id/client_secret, which are then ignored. Required for Microsoft Entra ID — see Prerequisites. Always on for the [Cross App Access](by-subject/bifrost/mcp/bifrost-mcp-auth-cross-app-access.md) profile |
| client_id | string | Yes, unless use_idp_credentials is true | The dedicated exchange application's client ID (env./vault. references supported) |
| client_secret | string | No | The exchange application's secret; omit for public clients. Ignored when use_idp_credentials is true (env./vault. references supported) |
| authorization_server_url | string | No | Overrides which Authorization Server the exchange is sent to. Only needed when audience is registered on a different Authorization Server than your SSO login uses — see Okta: per-resource Authorization Server. Leave unset for Entra and Auth0. Takes an issuer URL, from which the token endpoint is derived, or a full token endpoint URL ending in /token, which is used as is (Bifrost Enterprise). |

## Configuration reference (cont. 1)

| Field | Type | Required | Description |
| - | - | - | - |
| scopes | string\[] | No | Scopes requested on the exchanged token; include offline_access for a self-renewing admin discovery credential. For Okta, must include a custom scope defined on the target Authorization Server — standard OIDC scopes are not valid here. For Microsoft Entra ID, offline_access is the only scope Bifrost will combine with the audience's default resource access (<audience>/.default offline_access) — any other configured scope fully replaces the default instead of adding to it, matching Entra's own restriction on combining .default with other delegated scopes. |

client_id and client_secret are redacted in API responses, same as other MCP credential fields.

## Try it yourself

[examples/mcps/token-exchange-demo-server](https://github.com/maximhq/bifrost/tree/main/examples/mcps/token-exchange-demo-server) is a runnable MCP server for testing this end-to-end against a real identity provider (Okta, Entra, Keycloak, Auth0, or any generic OIDC provider). It validates every request's bearer token via real OIDC discovery and JWKS signature verification — no shortcuts — and exposes a whoami tool that echoes back the caller's identity claims, so you can confirm each caller's own identity reached the upstream server.

## Next Steps

* [Per-User OAuth](by-subject/bifrost/mcp/bifrost-mcp-auth-per-user-oauth.md) — when the upstream server runs its own OAuth and doesn't trust your IdP
* [Per-Caller Discovery](by-subject/bifrost/mcp/bifrost-mcp-per-caller-discovery.md) — each caller sees the tools their own identity reaches
* [MCP Authentication Overview](by-subject/bifrost/mcp/bifrost-mcp-auth-overview.md) — compare all auth types
* [Gateway Authentication](by-subject/bifrost/mcp/bifrost-mcp-gateway-auth.md) — identity modes and dual-credential behavior
