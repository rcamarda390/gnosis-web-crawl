---
title: "Per-User OAuth: How it works"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/auth/per-user-oauth.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Per-User OAuth: How it works."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-auth-per-user-oauth.md
  - by-subject/bifrost/mcp/bifrost-mcp-auth-per-user-oauth-2.md
  - by-subject/bifrost/mcp/bifrost-mcp-auth-per-user-oauth-4.md
---

# Per-User OAuth

> Source: https://docs.getbifrost.ai/mcp/auth/per-user-oauth.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Per-User OAuth: How it works.

## How it works

The same lazy-auth pattern is used on both the MCP Gateway (/mcp) and the LLM Gateway (/v1/chat/completions):

1. The caller sends a request with an identity (header or SSO).
2. The LLM (or MCP client) asks to invoke a tool on a per-user OAuth service.
3. Bifrost looks up an existing token for (identity, mcp_client):
   * Token found and active → upstream call goes out transparently
   * Missing, orphaned, or needs_reauth → Bifrost returns an mcp_auth_required payload with an inline authorize_url. The tool is not executed.
   * Rejected upstream (the provider expired or revoked it before the expiry Bifrost stored) → Bifrost refreshes it once and connects again, so the call goes ahead. If the provider refuses the refresh too, the token becomes needs_reauth and the same request returns mcp_auth_required.
4. The user opens the URL, completes the upstream OAuth flow, and Bifrost stores the resulting token against their identity.
5. The next request executes the tool normally.

Per-user OAuth lazy flow — identity → tool call → auth URL → upstream OAuth → tool executes

## What the auth URL looks like

LLM Gateway — authorize_url is on the response's extra_fields.mcp_auth_required block, and also embedded in the natural-language message so plain-text clients see it too:

```text theme={null}
Authentication required for Notion. Open this URL to connect your account: https://your-bifrost-domain.com/workspace/mcp-sessions/auth?flow=<flow-id>
```

VK and session-mode URLs may also carry a #t=<temp-token> fragment when [mcp_enable_temp_token_auth](by-subject/bifrost/mcp/bifrost-mcp-auth-overview.md) is turned on. User-mode URLs never do — they require SSO login regardless.

LLM Gateway response with mcp\_auth\_required and an inline authorize\_url

MCP Gateway — same string surfaces as a tool result message, so OAuth-capable MCP clients like Claude Code and Cursor see the URL inline in chat:

Auth URL surfaced inline in a Claude Code tool result

## The consent page

The URL points at a Bifrost dashboard page. It shows:

* Which MCP server is asking for authentication
* Which identity the resulting token will be bound to (VK name, signed-in user, or session ID)
* An Authenticate button that redirects to the upstream provider

After completing upstream OAuth, the user is redirected back to /api/oauth/callback, the code is exchanged for tokens server-side, and the token is stored against the identity.

Bifrost consent page at /workspace/mcp-sessions/auth?flow=\<id>, showing the MCP server, the identity, and an Authenticate button

When the #t=<temp-token> URL fragment is present, it authorizes anonymous browser visitors to complete the flow without a dashboard session. The fragment never reaches server logs (fragments are not sent in the request line). User-mode flow URLs never carry a temp token — visitors must complete SSO login first, and only the bound SSO user can finish the flow. See [Flow mode and access rules](by-subject/bifrost/mcp/bifrost-mcp-auth-overview.md) for the per-mode behavior and how to enable temp tokens for VK/session flows.

## Multi-server auth

If a single LLM turn triggers tool calls against multiple unauthenticated per-user MCP servers, the LLM only ever sees one mcp_auth_required at a time (the first un-authed service Bifrost hits). The user authenticates that one, retries, and the LLM is then prompted for the next un-authed service — until everything required for the turn is authenticated. A user signed in to the dashboard can avoid this by connecting their servers up front: see Connect before your first call.
