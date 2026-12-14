---
title: "Per-User OAuth: Connect before your first call"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/auth/per-user-oauth.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Per-User OAuth: Connect before your first call."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-auth-per-user-oauth.md
  - by-subject/bifrost/mcp/bifrost-mcp-auth-per-user-oauth-3.md
  - by-subject/bifrost/mcp/bifrost-mcp-auth-per-user-oauth-5.md
---

# Per-User OAuth

> Source: https://docs.getbifrost.ai/mcp/auth/per-user-oauth.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Per-User OAuth: Connect before your first call.

## Connect before your first call

A user signed in to the dashboard doesn't have to wait for a tool call to hand them a link. They can start their own sign-in up front, from the dashboard or the API:

* Dashboard: on Enterprise with SSO, Home → My access → MCP servers lists every MCP server the user can call, with how each one connects. Connect opens the provider's sign-in in the same tab and brings the user back to Home, where the row reads Connected. The same row offers Reconnect once a sign-in expires, Continue sign-in for one they started and did not finish, and Load tools or Refresh tools on a server with Per-Caller Discovery.
* API: POST /api/mcp/sessions/connect with the server's client ID returns the provider's authorize_url to open. See [Start a sign-in](by-subject/bifrost/mcp/bifrost-mcp-sessions.md).

The token is bound to the user, the same as one stored from an mcp_auth_required link, so it serves their calls through their own keys and sign-in. Only an enabled server that has passed admin verification can be connected this way.

## Identity modes

Every per-user OAuth row is bound to exactly one identity column. The mode is derived from request context at lookup time, with priority user > vk > session. See [Identity modes on the Auth overview](by-subject/bifrost/mcp/bifrost-mcp-auth-overview.md) for the full table.

A per-user request without any identity is rejected with an mcp_auth_required payload that explains the caller must send a VK, sign in, or set x-bf-mcp-session-id.

## Cross-gateway token sharing

Tokens are stored against an identity, not against a gateway. As long as the same identity reaches the gateway, the token is reused.

* Authenticate via the LLM Gateway with vk_xyz → that token is immediately usable on the MCP Gateway as long as the inbound request also carries vk_xyz.
* Authenticate via the MCP Gateway with x-bf-mcp-session-id=abc → the LLM Gateway can reuse it by sending the same x-bf-mcp-session-id header.
* Authenticate via enterprise SSO as user u_123 on either gateway → the other gateway also reuses the token automatically (no header to set).

## Configuration reference

After an MCP client is verified (via Web UI Create or via the config.json bootstrap flow), its auth_type is per_user_oauth with an oauth_config_id linking to the OAuth credentials Bifrost stored. You'll see this shape in API responses:

```json theme={null}
{
  "name": "notion",
  "connection_type": "http",
  "connection_string": "https://mcp.notion.so/sse",
  "auth_type": "per_user_oauth",
  "oauth_config_id": "oauth_cfg_abc123",
  "tools_to_execute": ["*"]
}
```

| Field | Type | Notes |
| - | - | - |
| auth_type | string | "per_user_oauth" |
| oauth_config_id | string | ID of the OAuth credentials row. Set automatically when admin verification completes; not a config.json input. |

> [!NOTE]
>
> MCP client names cannot contain hyphens — Bifrost prefixes tools as <client>-<tool> and uses the hyphen to split the two halves at execution time.

## Managing user tokens

Every per-user OAuth token shows up on the MCP Sessions page. From there callers can re-authenticate stale tokens, revoke rows outright, and see status (active, orphaned, needs_reauth).

See [MCP Sessions](by-subject/bifrost/mcp/bifrost-mcp-sessions.md) for the full lifecycle, the difference between orphaned and needs_reauth, and the auto-orphan-on-VK-change behavior.
