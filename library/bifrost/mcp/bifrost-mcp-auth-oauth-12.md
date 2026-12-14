---
title: "OAuth 2.0 Authentication: Troubleshooting"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/auth/oauth.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use OAuth 2.0 Authentication: Troubleshooting."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-auth-oauth.md
  - by-subject/bifrost/mcp/bifrost-mcp-auth-oauth-11.md
  - by-subject/bifrost/mcp/bifrost-mcp-auth-oauth-13.md
---

# OAuth 2.0 Authentication

> Source: https://docs.getbifrost.ai/mcp/auth/oauth.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use OAuth 2.0 Authentication: Troubleshooting.

## Troubleshooting

> [accordion] authorize_url not returned on create
>
> * Ensure auth_type is exactly "oauth"
> * Confirm oauth_config is on the request body
> * Provide authorize_url or a server_url Bifrost can discover from

> [accordion] Token refresh fails / tools say oauth token expired
>
> * Check that the refresh token is still valid (some providers expire refresh tokens after long idle)
> * If the client was disabled for a long stretch, background refresh was paused for it — the refresh token may have expired at the provider in the meantime
> * If the provider never issued a refresh token at all, the client will hit this at every access-token expiry; append the provider's offline-access parameters to authorize_url (see the warning under Automatic refresh)
> * Verify scopes are still sufficient
> * Re-authorize: choose Reauthorize from the client's actions menu (or POST /api/mcp/client/{id}/reauthorize); see Reauthorization

> [accordion] Callback hangs at /api/oauth/callback
>
> * Confirm Bifrost is reachable at the registered redirect URI (DNS, firewall, reverse-proxy headers)
> * Check mcp_external_client_url matches what was registered upstream
> * Look at Bifrost logs for oauth errors

> [accordion] Invalid redirect URI from the upstream provider
>
> You changed Bifrost's public URL after the upstream client was registered. Use Reauthorize with a new client so Bifrost re-runs DCR with the new URL; for manually registered credentials, add the new redirect URI at the provider's dashboard and then reauthorize.

## Troubleshooting (cont. 1)

> [accordion] Sign-in fails: the response did not come from this MCP server's authorization server
>
> The provider's response named a different authorization server than the one Bifrost sent the user to, or left that out although the provider says it always includes it. Bifrost refuses such a response before using the authorization code. If it keeps happening for one provider, its configuration is inconsistent: check that the issuer in its OAuth metadata matches the address the MCP server points to.

> [accordion] invalid_client: Invalid client_id on refresh, and Reauthorize does not help
>
> The provider has stopped recognising the client_id itself, not just the token issued under it, so redoing consent with the same client fails at the code exchange the same way the refresh did. This is common with Dynamic Client Registration, where the provider's client registry is often in memory and does not survive a restart.
>
> Use Reauthorize with a new client to register a replacement client and run consent against it. Note that this signs out every credential bound to the server, including every end user's on a per_user_oauth server.
>
> If the provider has no registration_url, register a client in its dashboard by hand, set the new client_id / client_secret on the MCP client, and then reauthorize.
