---
title: "OAuth 2.0 Authentication: Troubleshooting"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/auth/oauth.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use OAuth 2.0 Authentication: Troubleshooting."
relates_to: ["bifrost-mcp-auth-oauth", "bifrost-mcp-auth-oauth-6"]
---

# OAuth 2.0 Authentication

> Source: https://docs.getbifrost.ai/mcp/auth/oauth.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use OAuth 2.0 Authentication: Troubleshooting.

## Troubleshooting

<AccordionGroup>
  <Accordion title="`authorize_url` not returned on create">
    * Ensure `auth_type` is exactly `"oauth"`
    * Confirm `oauth_config` is on the request body
    * Provide `authorize_url` or a `server_url` Bifrost can discover from
  </Accordion>

  <Accordion title="Token refresh fails / tools say `oauth token expired`">
    * Check that the refresh token is still valid (some providers expire refresh tokens after long idle)
    * If the client was disabled for a long stretch, background refresh was paused for it — the refresh token may have expired at the provider in the meantime
    * If the provider never issued a refresh token at all, the client will hit this at every access-token expiry; append the provider's offline-access parameters to `authorize_url` (see the warning under [Automatic refresh](#automatic-refresh))
    * Verify scopes are still sufficient
    * Re-authorize: click **Reauthorize** on the client (or `POST /api/mcp/client/{id}/reauthorize`); see [Reauthorization](#reauthorization)
  </Accordion>

  <Accordion title="Callback hangs at `/api/oauth/callback`">
    * Confirm Bifrost is reachable at the registered redirect URI (DNS, firewall, reverse-proxy headers)
    * Check `mcp_external_client_url` matches what was registered upstream
    * Look at Bifrost logs for `oauth` errors
  </Accordion>

  <Accordion title="`Invalid redirect URI` from the upstream provider">
    You changed Bifrost's public URL after the upstream client was registered. Delete and recreate the client so Bifrost re-runs DCR with the new URL; for manually registered credentials, add the new redirect URI at the provider's dashboard and then [reauthorize](#reauthorization).
  </Accordion>
</AccordionGroup>

***

## API reference

| Endpoint | Method | Purpose |
| - | - | - |
| `/api/mcp/client` | POST | Create MCP client; returns `pending_oauth` + `authorize_url` |
| `/api/mcp/client/{id}/initiate-verification` | POST | Start authorization for a `pending_verification` client declared in config.json (`{id}` = MCP client ID); returns `authorize_url` + `status_url` + `complete_url` |
| `/api/mcp/client/{id}/complete-oauth` | POST | Finalize after upstream redirect lands on `/api/oauth/callback` (`{id}` = `oauth_config_id`) |
| `/api/mcp/client/{id}/reauthorize` | POST | Redo consent for a `needs_reauth` client without delete-and-recreate (`{id}` = MCP client ID); returns the same `pending_oauth` payload as create |
| `/api/oauth/callback` | GET | Upstream provider redirects here; handled internally |
| `/api/oauth/config/{oauth_config_id}/status` | GET | Current OAuth config status + token metadata |
| `/api/oauth/config/{oauth_config_id}` | DELETE | Revoke token + remove OAuth config |

***

## Security notes

* Tokens are stored encrypted at rest (set `BIFROST_ENCRYPTION_KEY`)
* PKCE is enforced automatically for public clients
* The OAuth `state` parameter is verified server-side for CSRF protection
* Use HTTPS — most upstream providers refuse HTTP redirect URIs in production
* Request only the scopes your tools need

***

## Next Steps

* [Per-User OAuth](./per-user-oauth) — when each user should authenticate themselves
* [Headers](./headers) — when there's no OAuth, just a static key
* [MCP Sessions](../sessions) — per-user credential lifecycle (does not surface server-level OAuth)

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
