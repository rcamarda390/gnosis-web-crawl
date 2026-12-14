---
title: "Per-User OAuth: Public URL configuration"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/auth/per-user-oauth.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Per-User OAuth: Public URL configuration."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-auth-per-user-oauth.md
  - by-subject/bifrost/mcp/bifrost-mcp-auth-per-user-oauth-5.md
---

# Per-User OAuth

> Source: https://docs.getbifrost.ai/mcp/auth/per-user-oauth.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Per-User OAuth: Public URL configuration.

## Public URL configuration

The consent page URL Bifrost builds (/workspace/mcp-sessions/auth?flow=…) and the redirect_uri Bifrost registers with upstream OAuth providers are both derived from the request Host header by default. Behind a reverse proxy, override them with:

* mcp_external_client_url — public base URL for both the consent page and the redirect_uri Bifrost registers with upstream providers

See [Reverse Proxy configuration →](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-client.md) for the full reference.

> [!WARNING]
>
> Changing mcp_external_client_url after an upstream provider has been registered breaks already-authorized clients. Upstream providers lock the redirect_uri to whatever was registered during Dynamic Client Registration. To recover, clear the stored OAuth client credentials for the affected MCP server so Bifrost re-registers with the new URL.

## Next Steps

* [Per-User Headers](by-subject/bifrost/mcp/bifrost-mcp-auth-per-user-headers.md) — when there's no upstream OAuth, just per-user API keys
* [OAuth 2.0](by-subject/bifrost/mcp/bifrost-mcp-auth-oauth.md) — admin authenticates once, shared token for all requests
* [Per-Caller Discovery](by-subject/bifrost/mcp/bifrost-mcp-per-caller-discovery.md) — each user sees the tools their own account has
* [MCP Sessions](by-subject/bifrost/mcp/bifrost-mcp-sessions.md) — token states, re-authenticate, revoke
* [MCP Gateway Mode](by-subject/bifrost/mcp/bifrost-mcp-overview.md) — expose Bifrost as an MCP server for Claude Code / Cursor
