---
title: "OAuth 2.0 Authentication: API reference"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/auth/oauth.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use OAuth 2.0 Authentication: API reference."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-auth-oauth.md
  - by-subject/bifrost/mcp/bifrost-mcp-auth-oauth-12.md
---

# OAuth 2.0 Authentication

> Source: https://docs.getbifrost.ai/mcp/auth/oauth.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use OAuth 2.0 Authentication: API reference.

## API reference

| Endpoint | Method | Purpose |
| - | - | - |
| /api/mcp/client | POST | Create MCP client; returns pending_oauth + authorize_url |
| /api/mcp/client/{id}/initiate-verification | POST | Start authorization for a pending_verification client declared in config.json ({id} = MCP client ID); returns authorize_url + status_url + complete_url |
| /api/mcp/client/{id}/complete-oauth | POST | Finalize after upstream redirect lands on /api/oauth/callback ({id} = oauth_config_id) |
| /api/mcp/client/{id}/reauthorize | POST | Redo consent for a needs_reauth client without delete-and-recreate ({id} = MCP client ID); returns the same pending_oauth payload as create |
| /api/mcp/client/{id}/reregister | POST | Register a replacement OAuth client, then redo consent against it, for a provider that no longer recognises the client_id it issued ({id} = MCP client ID); same payload plus registered_client_id / previous_client_id |
| /api/oauth/callback | GET | Upstream provider redirects here; handled internally |
| /api/oauth/config/{oauth_config_id}/status | GET | Current OAuth config status + token metadata |
| /api/oauth/config/{oauth_config_id} | DELETE | Revoke token + remove OAuth config |

## Security notes

* Tokens are stored encrypted at rest (set BIFROST_ENCRYPTION_KEY)
* PKCE is enforced automatically for public clients
* The OAuth state parameter is verified server-side for CSRF protection
* Bifrost compares the issuer an authorization response names with the authorization server it sent the user to, and refuses a mismatch. A response without an issuer is refused when that authorization server advertises that it always sends one; authorization servers that do not send it are not checked this way
* Use HTTPS — most upstream providers refuse HTTP redirect URIs in production
* Request only the scopes your tools need

## Next Steps

* [Per-User OAuth](by-subject/bifrost/mcp/bifrost-mcp-auth-per-user-oauth.md) — when each user should authenticate themselves
* [Headers](by-subject/bifrost/mcp/bifrost-mcp-auth-headers.md) — when there's no OAuth, just a static key
* [MCP Sessions](by-subject/bifrost/mcp/bifrost-mcp-sessions.md) — per-user credential lifecycle (does not surface server-level OAuth)
