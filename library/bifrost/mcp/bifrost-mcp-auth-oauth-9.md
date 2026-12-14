---
title: "OAuth 2.0 Authentication: Reauthorization"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/auth/oauth.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use OAuth 2.0 Authentication: Reauthorization."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-auth-oauth.md
  - by-subject/bifrost/mcp/bifrost-mcp-auth-oauth-8.md
  - by-subject/bifrost/mcp/bifrost-mcp-auth-oauth-10.md
---

# OAuth 2.0 Authentication

> Source: https://docs.getbifrost.ai/mcp/auth/oauth.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use OAuth 2.0 Authentication: Reauthorization.

## Reauthorization

A shared OAuth client whose credential permanently dies lands in the needs_reauth connection state: the client was authorized and connected at least once, but the token can no longer be refreshed (provider-side revocation, expired refresh token, or a credential rotation). This is distinct from pending_verification, which means initial setup never completed.

needs_reauth is sticky: the health monitor and enable/disable toggles will not flip the client back to healthy or unstable, and the Reconnect action is disabled for it (reconnecting cannot help when the credential itself is dead). Only a human redoing consent clears it.

From the dashboard, open the server's actions menu (⋯) in the MCP Server Catalog and choose Reauthorize. The client's State column and its sheet show a Needs Reauth badge until then. Bifrost redoes the OAuth consent flow in a popup against the currently stored credentials, and on completion reconnects the client.

MCP Server Catalog with a shared OAuth client in Needs Reauth state and Reauthorize highlighted in its actions menu

The same flow is scriptable via POST /api/mcp/client/{id}/reauthorize ({id} = MCP client ID):

```bash theme={null}
curl -X POST http://localhost:8080/api/mcp/client/mcp_client_abc123/reauthorize
```

The response is the same pending_oauth payload the create flow returns (oauth_config_id, authorize_url, expires_at, complete_url, status_url, next_steps): open authorize_url in a browser, poll status_url until authorized, then POST complete_url. On completion the client reconnects and the response reads "MCP client re-authorized and reconnected successfully".

## Reauthorization (cont. 1)

Error cases: 400 if the client's auth_type is not OAuth-based, or if it never completed initial authorization (use initiate-verification instead); 404 for an unknown ID; 503 when no OAuth provider is configured. For per_user_oauth clients the endpoint repairs the retained admin discovery credential instead, and is gated accordingly; see [Per-User OAuth](by-subject/bifrost/mcp/bifrost-mcp-auth-per-user-oauth.md).

## Reauthorizing with a new client

Reauthorization reuses the client_id already stored on the OAuth config. That is the right default, but it cannot recover a client whose provider has stopped recognising that client_id altogether. Authorization servers that hand out clients through Dynamic Client Registration commonly keep the registry in memory, so a provider restart can drop every client it ever issued.

Once that happens the stored client_id is rejected everywhere it is used:

* background refresh fails, and the credential lands in needs_reauth with a status reason like provider rejected the refresh (HTTP 401, invalid_client: Invalid client_id)
* Reauthorize fails the same way, because the authorize request and the code exchange behind it both present the same unknown client

The repair is to register a replacement client first. From the dashboard, open the server's actions menu and choose Reauthorize with a new client. Bifrost registers a fresh client at the provider's registration_url, writes it over the stored credentials, and then runs the normal consent flow against it. The credential block flags this case: when a needs_reauth credential's status reason names invalid_client, it says so and points at this action.

> [!WARNING]
>
> Replacing the client_id marks every credential Bifrost stored under the old one needs_reauth and stops using it, since none of them can be refreshed against a client the provider no longer associates them with. It does not revoke the access tokens the provider already issued: Bifrost never calls the provider's revocation endpoint (see Revoke), so those can stay valid at the provider until they expire. On a shared oauth server that is the one connection credential. On a per_user_oauth server it is every end user's credential as well, and each of them will have to sign in again. Plain Reauthorize leaves end users alone; only this action touches them.
