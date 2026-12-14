---
title: "MCP Authentication: The mcp_enable_temp_token_auth toggle"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/auth/overview.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use MCP Authentication: The mcp_enable_temp_token_auth toggle."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-auth-overview.md
  - by-subject/bifrost/mcp/bifrost-mcp-auth-overview-3.md
  - by-subject/bifrost/mcp/bifrost-mcp-auth-overview-5.md
---

# MCP Authentication

> Source: https://docs.getbifrost.ai/mcp/auth/overview.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use MCP Authentication: The mcp_enable_temp_token_auth toggle.

## The mcp_enable_temp_token_auth toggle

By default Bifrost does not mint temp tokens for any flow. VK/session flow URLs still work, but completing them requires the visiting browser to already have a dashboard session. Turn the toggle on to let anonymous browsers complete VK/session flows via a short-lived #t=<temp-token> URL fragment (15-minute TTL; fragments never reach server logs because they're not sent in the request line).

User-mode flows ignore the toggle — they always require SSO login.

> [tab] Web UI
>
> MCP Config Toggle Allow Temp Token Auth
>
> 1. Navigate to MCP Gateway → MCP Settings in the sidebar
> 2. Toggle Allow Temp Token Auth Links on (the same setting is on Settings → Gateways, so it also applies to Claude Code sign-ins)
> 3. Click Save Changes

> [tab] API
>
> ```bash theme={null}
> curl -X PUT http://localhost:8080/api/config \
>   -H "Content-Type: application/json" \
>   -d '{
>     "client_config": {
>       "mcp_enable_temp_token_auth": true
>     }
>   }'
> ```

> [tab] config.json
>
> ```json theme={null}
> {
>   "client": {
>     "mcp_enable_temp_token_auth": true
>   }
> }
> ```

When the toggle is off (the default), a VK/session flow URL has no #t=… fragment and the visitor needs an active Bifrost dashboard session to complete the page.

## How per-user auth works (lazy auth)

The same lazy-auth pattern applies to both per_user_oauth and per_user_headers, on both the MCP Gateway (/mcp) and the LLM Gateway (/v1/chat/completions):

1. The caller sends a request carrying an identity (header or SSO).
2. The LLM (or MCP client) asks to invoke a tool on a per-user MCP server.
3. Bifrost looks up an existing credential for (identity, mcp_client):
   * Found and active → upstream call goes out transparently, result comes back.
   * Missing or non-active → Bifrost returns an mcp_auth_required payload with an inline URL. The tool is not executed.
4. The user opens the URL:
   * For per_user_oauth, it points at the upstream provider's authorize page (via a Bifrost consent screen).
   * For per_user_headers, it points at a Bifrost form where the user enters their header values.
5. On completion, Bifrost stores the credential against the caller's identity.
6. The next request executes the tool normally — no re-auth, no special handling.

Per-user lazy auth — identity → tool call → auth URL → user submits → tool executes

The auth URL surfaces in two places:

* LLM Gateway — in the response's extra_fields.mcp_auth_required block, and embedded in the natural-language message so plain-text clients (curl, basic SDK wrappers) see it too.
* MCP Gateway — as a tool result message, so OAuth-capable MCP clients like Claude Code and Cursor see the URL inline in chat.

The mcp_auth_required payload carries a kind discriminator ("oauth" or "headers") so SDKs can branch. Plain-text clients can just open the URL.

## Which tools callers see

By default, every caller of a per-user server sees the same tool list: the one discovered with the admin's credential when the server was verified. With [Per-Caller Discovery](by-subject/bifrost/mcp/bifrost-mcp-per-caller-discovery.md) on, each user or virtual key sees the tools, prompts and resources their own credential discovers instead, and is offered a <server>-connect tool until they have connected. It applies to per_user_oauth, per_user_headers and token_exchange servers.

## Sessions and lifecycle

Every per-user credential — OAuth tokens and submitted headers — shows up on the MCP Sessions page. From there callers can:

* See the credential's status (active, pending, orphaned, needs_reauth, needs_update)
* Re-authenticate an OAuth row whose upstream token went stale
* Edit values on a header row when their key changes
* Revoke a credential outright

Bifrost also keeps credentials in sync with the VK ↔ MCP allowlist automatically: when an admin removes a VK's access to an MCP, the matching credentials flip to orphaned (invisible to runtime). When access is restored, the same rows reactivate. See [MCP Sessions](by-subject/bifrost/mcp/bifrost-mcp-sessions.md) for the full lifecycle.
