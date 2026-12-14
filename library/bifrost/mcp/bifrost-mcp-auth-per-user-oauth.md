---
title: "Per-User OAuth"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/auth/per-user-oauth.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Per-User OAuth."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-auth-per-user-oauth-2.md
---

# Per-User OAuth

> Source: https://docs.getbifrost.ai/mcp/auth/per-user-oauth.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Per-User OAuth.

> Each end-user authenticates with the upstream MCP service under their own credentials. Same lazy-auth model on the MCP Gateway and the LLM Gateway.

## Overview

auth_type: "per_user_oauth" lets each end-user connect to an upstream MCP service (Notion, GitHub, Sentry, etc.) under their own account. Bifrost stores one OAuth token per (identity, mcp_client) and reuses it on every later call.

If a single shared admin token is fine, use [OAuth 2.0](by-subject/bifrost/mcp/bifrost-mcp-auth-oauth.md) instead.

This auth type is only valid for HTTP connections. It is refused on an SSE or STDIO client, because each call opens its own connection: the API answers 400, and a config.json client is skipped at boot with an error naming it.

> [!NOTE]
>
> This page covers upstream per-user OAuth — Bifrost holding a token *for* an upstream MCP service on behalf of each end-user, resolved lazily on the first tool call that needs it. Identity is asserted by the caller via headers (or upstream SSO).
>
> This is separate from Bifrost acting as an OAuth 2.1 Authorization Server *for inbound* /mcp clients (browser consent + .well-known discovery), which is covered in [Gateway Authentication](by-subject/bifrost/mcp/bifrost-mcp-gateway-auth.md).

| | Server-level OAuth (oauth) | Per-user OAuth (per_user_oauth) |
| - | - | - |
| Who authenticates | Admin, once at setup | Each end-user individually |
| Token scope | Shared across all requests | Per-identity, per-MCP-server |
| Identity required | No | Yes (VK, signed-in user, or session ID) |
| Sessions UI | Not surfaced | One row per (identity, MCP) |

> [!TIP]
>
> By default every user sees the tool list the admin's login discovered. If the upstream service gives different accounts different tools, turn on [Per-Caller Discovery](by-subject/bifrost/mcp/bifrost-mcp-per-caller-discovery.md) so each user sees the tools their own account has.

## Setup

Per-user OAuth needs a one-time admin test login so Bifrost can verify the OAuth configuration and discover the tool list from the upstream service. The admin's bootstrap token is retained after verification as the admin discovery credential, used only to keep the tool list fresh; per-user tokens are minted lazily by end-users at runtime, and end-user traffic never uses the admin token. With [Per-Caller Discovery](by-subject/bifrost/mcp/bifrost-mcp-per-caller-discovery.md) on, the admin login only verifies the setup and is not kept.

You can run the admin verification either from the Web UI during create, or from a config.json-declared client by clicking Verify in the UI after Bifrost boots.

> [tab] Web UI
>
> 1. Navigate to MCP Gateway in the sidebar
> 2. Click New MCP Server
> 3. Pick HTTP as the connection type, fill in the Connection URL
> 4. Set Auth Type to Per-User OAuth 2.0
> 5. Fill in the OAuth fields:
>    * Client ID (optional — leave blank for Dynamic Client Registration)
>    * Client Secret (optional — omit for PKCE public clients)
>    * Authorize URL / Token URL (optional — leave blank for OAuth discovery)
>    * Scopes (comma-separated)
> 6. Click Create — Bifrost runs a test OAuth flow in a popup as the admin
> 7. Complete the upstream sign-in
> 8. The MCP client is persisted with the discovered tool list and made available for end-users
>
> MCP client form with Auth Type set to Per-User OAuth 2.0 and the OAuth fields ready for setup
