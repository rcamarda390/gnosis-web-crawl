---
title: "Per-User OAuth: Admin discovery credential"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/auth/per-user-oauth.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Per-User OAuth: Admin discovery credential."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-auth-per-user-oauth.md
  - by-subject/bifrost/mcp/bifrost-mcp-auth-per-user-oauth-4.md
  - by-subject/bifrost/mcp/bifrost-mcp-auth-per-user-oauth-6.md
---

# Per-User OAuth

> Source: https://docs.getbifrost.ai/mcp/auth/per-user-oauth.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Per-User OAuth: Admin discovery credential.

## Admin discovery credential

> [!NOTE]
>
> A client with [Per-Caller Discovery](by-subject/bifrost/mcp/bifrost-mcp-per-caller-discovery.md) on keeps no admin discovery credential: each user's tools are discovered with their own token, so nothing in this section applies to it.

The admin's one-time bootstrap token is not thrown away after verification: Bifrost retains it as a client-level admin discovery credential (auth mode admin). Its role is deliberately narrow:

* Tool-list refresh only. The periodic tool syncer uses it for a one-shot connect, tools/list, disconnect cycle on the client's tool sync interval. It is never used for end-user tool calls; those always run under the caller's own token.
* Proactively refreshed. The background token refresh worker keeps it alive alongside shared-client tokens, so tool discovery keeps working without anyone logging in again.
* Invisible on the sessions page. Admin credentials are excluded from [MCP Sessions](by-subject/bifrost/mcp/bifrost-mcp-sessions.md); they are managed from the server's view sheet and actions menu instead.

If the admin credential permanently dies (refresh rejected, provider-side revocation, or a credential rotation), the server's state shows as needs_reauth in the servers table and on its view sheet. This is a display-level state: end-user credentials and tool calls keep working, only tool-list refresh pauses until an admin repairs it. Clients verified before Bifrost retained admin credentials have no admin row and simply stay healthy.

To repair it, open the server's actions menu (⋯) in the MCP Server Catalog and choose Refresh admin credential: Bifrost redoes the admin consent flow, verifies the fresh token upstream, re-discovers tools, and installs the token as the new admin credential. If verification fails, the fresh token is revoked and the previous credential and tool set are left untouched, so the repair is safely retryable.

## Admin discovery credential (cont. 1)

MCP Server Catalog with a per-user OAuth client in Needs Reauth state and Refresh admin credential highlighted in its actions menu

The same repair is scriptable via POST /api/mcp/client/{id}/reauthorize ({id} = MCP client ID). It runs a fresh admin consent flow against the client's stored OAuth config whether or not the current admin credential needs repair, and end-user tokens are untouched either way. The response is the standard pending_oauth payload (authorize_url, status_url, complete_url); complete it the same way as the scriptable verification flow. A client still in its first sign-in gets 400 (use initiate-verification instead), and so does a client with Per-Caller Discovery on, which has no admin credential to refresh.

## Periodic tool sync

Per-user clients hold no persistent upstream connection, but their tool list still refreshes on a schedule using the admin discovery credential. A client with [Per-Caller Discovery](by-subject/bifrost/mcp/bifrost-mcp-per-caller-discovery.md) on has no tool list of its own and does no periodic sync: each user's tools are discovered again from their session instead (see [Keeping discoveries current](by-subject/bifrost/mcp/bifrost-mcp-per-caller-discovery.md)). The cadence follows the per-client tool_sync_interval (minutes, on the create/update API):

* Positive: sync every N minutes for this client
* 0 / unset: inherit the global mcp_tool_sync_interval client setting (minutes, default 10)
* Negative: disable periodic sync for this client

A failed sync keeps the existing tool set and retries on the next cycle. In config.json, the field also accepts duration strings such as "10m" (recommended); a bare number there is a legacy nanosecond value, unlike the API which takes minutes.

Every sync's result persists to the database (skipped when it's byte-identical to what's already stored), so a restart doesn't revert the tool list to whatever was discovered at the client's original bootstrap verification.
