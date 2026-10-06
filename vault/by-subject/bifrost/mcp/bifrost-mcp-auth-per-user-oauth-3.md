---
title: "Per-User OAuth: How it works"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/auth/per-user-oauth.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Per-User OAuth: How it works."
relates_to: ["bifrost-mcp-auth-per-user-oauth", "bifrost-mcp-auth-per-user-oauth-2", "bifrost-mcp-auth-per-user-oauth-4"]
---

# Per-User OAuth

> Source: https://docs.getbifrost.ai/mcp/auth/per-user-oauth.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Per-User OAuth: How it works.

## How it works

The same lazy-auth pattern is used on both the **MCP Gateway** (`/mcp`) and the **LLM Gateway** (`/v1/chat/completions`):

1. The caller sends a request with an identity (header or SSO).
2. The LLM (or MCP client) asks to invoke a tool on a per-user OAuth service.
3. Bifrost looks up an existing token for `(identity, mcp_client)`:
   * **Token found and `active`** → upstream call goes out transparently
   * **Missing, `orphaned`, or `needs_reauth`** → Bifrost returns an `mcp_auth_required` payload with an inline `authorize_url`. The tool is **not** executed.
4. The user opens the URL, completes the upstream OAuth flow, and Bifrost stores the resulting token against their identity.
5. The next request executes the tool normally.

<Frame>
  <img src="https://mintcdn.com/bifrost/XlPVYgXkIjrC4Czp/media/ui-mcp-per-user-oauth-flow-lazy.svg?fit=max&auto=format&n=XlPVYgXkIjrC4Czp&q=85&s=8d7be8801d1b05dca03bfae2ed065e71" alt="Per-user OAuth lazy flow — identity → tool call → auth URL → upstream OAuth → tool executes" width="980" height="640" data-path="media/ui-mcp-per-user-oauth-flow-lazy.svg" />
</Frame>

## What the auth URL looks like

**LLM Gateway** — `authorize_url` is on the response's `extra_fields.mcp_auth_required` block, and also embedded in the natural-language message so plain-text clients see it too:

```text theme={null}
Authentication required for Notion. Open this URL to connect your account: https://your-bifrost-domain.com/workspace/mcp-sessions/auth?flow=<flow-id>
```

VK and session-mode URLs may also carry a `#t=<temp-token>` fragment when [`mcp_enable_temp_token_auth`](./overview#the-mcp_enable_temp_token_auth-toggle) is turned on. User-mode URLs never do — they require SSO login regardless.

<Frame>
  <img src="https://mintcdn.com/bifrost/5H4WA1tDyZD19dUT/media/ui-mcp-per-user-oauth-llm-prompt-llm.png?fit=max&auto=format&n=5H4WA1tDyZD19dUT&q=85&s=653017b065a5f1e4fad6ee172f4e3311" alt="LLM Gateway response with mcp_auth_required and an inline authorize_url" width="2538" height="2008" data-path="media/ui-mcp-per-user-oauth-llm-prompt-llm.png" />
</Frame>

**MCP Gateway** — same string surfaces as a tool result message, so OAuth-capable MCP clients like Claude Code and Cursor see the URL inline in chat:

<Frame>
  <img src="https://mintcdn.com/bifrost/5H4WA1tDyZD19dUT/media/ui-mcp-per-user-oauth-llm-prompt-mcp.png?fit=max&auto=format&n=5H4WA1tDyZD19dUT&q=85&s=a7a81c5827afd0cc7f9101d96a1ab0d4" alt="Auth URL surfaced inline in a Claude Code tool result" width="3492" height="1455" data-path="media/ui-mcp-per-user-oauth-llm-prompt-mcp.png" />
</Frame>

## The consent page

The URL points at a Bifrost dashboard page. It shows:

* Which **MCP server** is asking for authentication
* Which **identity** the resulting token will be bound to (VK name, signed-in user, or session ID)
* An **Authenticate** button that redirects to the upstream provider

After completing upstream OAuth, the user is redirected back to `/api/oauth/callback`, the code is exchanged for tokens server-side, and the token is stored against the identity.
