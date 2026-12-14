---
title: "Gateway Authentication: Managing Grants"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/gateway-auth.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Gateway Authentication: Managing Grants."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-gateway-auth.md
  - by-subject/bifrost/mcp/bifrost-mcp-gateway-auth-5.md
  - by-subject/bifrost/mcp/bifrost-mcp-gateway-auth-7.md
---

# Gateway Authentication

> Source: https://docs.getbifrost.ai/mcp/gateway-auth.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Gateway Authentication: Managing Grants.

## Managing Grants

Each completed OAuth connection is a grant — a refresh-token lineage Bifrost issued to a client. The OAuth Grants page lists them: the client, the bound identity, when the grant was created, and when it was last used, with a Revoke action.

OAuth Grants table with revoke action

Revoking a grant stops its refresh token from rotating immediately, so the client can no longer renew access.

The page is backed by GET /api/oauth2/sessions (list active grants, filtered and paginated) and DELETE /api/oauth2/sessions/{id} (revoke a grant), so the same operations are scriptable.

> [!NOTE]
>
> A revoked grant's current access token is a short-lived JWT that keeps working on /mcp until it expires (up to access_token_ttl, default 600 seconds). After that the client is fully cut off and must reconnect through the consent flow.
>
> This is deliberate: a holder of the virtual key or user credentials can always start a new authorized session, so invalidating the access token mid-flight adds little security while costing a per-request lookup. Lower access_token_ttl for a tighter window.

> [!NOTE]
>
> The OAuth Grants page lists credentials Bifrost issued to clients for inbound /mcp access. This is distinct from [MCP Sessions](by-subject/bifrost/mcp/bifrost-mcp-sessions.md), which tracks per-user credentials Bifrost holds for upstream MCP servers.

## Token Lifetime & Revocation

* Access tokens are JWTs valid for access_token_ttl (default 600s). On every /mcp request Bifrost validates the JWT (signature, expiry, issuer, and audience) and confirms the bound identity still exists: a user-mode token is rejected with 401 when the user is gone, and a vk-mode token resolves to its key, which governance refuses with 403 when it is inactive or expired, the same way the inference endpoints refuse it. The identity check reads an in-memory cache, so in the common case it adds no database round-trip (vk-mode falls back to a single store lookup only on a cache miss).
* Refresh tokens rotate on each use and have no fixed expiry. A token is invalidated by rotation, by the bound virtual key becoming inactive, expiring or being deleted, by the bound user becoming inactive or deleted, or by an explicit revoke. An expired virtual key also cannot consent to a new grant.
* Authorization codes are single-use. Exchanging a code a second time returns 400 invalid_grant and revokes the refresh token its first exchange issued, since a replayed code may have been stolen. The access token from that first exchange keeps working until it expires.
* Rotating a virtual key (POST /api/governance/virtual-keys/{id}/rotate, bulk rotation, or a scheduled rotation) revokes every vk-mode grant that key minted: their refresh tokens return invalid_grant on the next refresh, and authorization codes consented to with the key but not yet exchanged can no longer be exchanged. The revocation and the new key value are saved together, so a rotation that fails changes neither. Clients connected through the key must complete the OAuth flow again with the new value. The rotation cooldown keeps the old key value working for direct use; it does not keep grants alive.
