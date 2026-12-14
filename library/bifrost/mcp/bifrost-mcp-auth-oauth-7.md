---
title: "OAuth 2.0 Authentication: Authorization server changes (cont. 1)"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/auth/oauth.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use OAuth 2.0 Authentication: Authorization server changes (cont. 1)."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-auth-oauth.md
  - by-subject/bifrost/mcp/bifrost-mcp-auth-oauth-6.md
  - by-subject/bifrost/mcp/bifrost-mcp-auth-oauth-8.md
---

# OAuth 2.0 Authentication

> Source: https://docs.getbifrost.ai/mcp/auth/oauth.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use OAuth 2.0 Authentication: Authorization server changes (cont. 1).

## Authorization server changes (cont. 1)

If the MCP server lists several authorization servers, the one its credentials belong to stays in use for as long as it is listed, even when another listed server answers first.

## OAuth servers on localhost or a private network

Bifrost's OAuth requests to an MCP server (discovery, dynamic client registration, token exchange, and refresh) reach only public addresses by default. Every hop after the first comes from the previous response, so the MCP server decides where Bifrost sends them. To use an OAuth-protected MCP server that runs on the same host or inside your network, list its host, IP address, or CIDR range in the OAuth private network allowlist:

* Entries are hostnames, IP addresses, or CIDR ranges, with no scheme or port (localhost, 127.0.0.1, ::1, 10.20.0.0/16, mcp.internal.example).
* The allowlist applies only to MCP servers added by an authenticated admin or declared in config.json. Servers added while dashboard authentication was off stay public-only.
* Changing the allowlist over the API or in the UI requires dashboard authentication.
* Link-local and cloud metadata addresses (for example 169.254.169.254) are always refused, and an entry that covers them is rejected.
* Plain MCP connections without OAuth are not affected: an authenticated admin can already add http://localhost:... servers.

> [tab] Web UI
>
> Open MCP Settings and add each entry under OAuth Private Network Allowlist (press Enter or comma after each one), then save.

> [tab] API
>
> PUT /api/config takes the whole client_config, so read the current one, set mcp_oauth_private_allowlist, and send it back. Both calls need the admin credentials:
>
> ```bash theme={null}
> curl -s -u "$BIFROST_ADMIN_USER:$BIFROST_ADMIN_PASSWORD" http://localhost:8080/api/config \
>   | jq '{client_config: (.client_config + {mcp_oauth_private_allowlist: ["localhost", "127.0.0.1", "::1"]})}' \
>   | curl -X PUT -u "$BIFROST_ADMIN_USER:$BIFROST_ADMIN_PASSWORD" http://localhost:8080/api/config \
>       -H "Content-Type: application/json" -d @-
> ```
>
> A client_config without mcp_oauth_private_allowlist keeps the current list; "mcp_oauth_private_allowlist": [] clears it. Changing it while dashboard authentication is off returns 403.

## OAuth servers on localhost or a private network (cont. 1)

> [tab] config.json
>
> ```json theme={null}
> {
>   "mcp": {
>     "tool_manager_config": {
>       "oauth_private_allowlist": ["localhost", "127.0.0.1", "::1"]
>     }
>   }
> }
> ```
>
> An invalid entry stops Bifrost at startup.

## Status

```bash theme={null}
curl http://localhost:8080/api/oauth/config/oauth_cfg_abc123/status
```

```json theme={null}
{
  "id": "oauth_cfg_abc123",
  "status": "authorized",
  "created_at": "2026-05-20T10:00:00Z",
  "expires_at": "2026-05-27T10:00:00Z",
  "token_id": "oauth_token_xyz",
  "token_expires_at": "2026-05-22T10:00:00Z",
  "token_scopes": ["mcp:read", "mcp:write"]
}
```

Status values:

* pending — admin hasn't authorized yet
* authorized — token is valid and active
* failed — authorization failed or token is invalid
* revoked — the token was revoked (via DELETE); the config row is retained with no live token

When a stored token permanently dies later (refresh rejected, provider-side revocation), the status flips on the token row, not on the OAuth config: the token moves to needs_reauth and the MCP client's connection state shows needs_reauth. The OAuth config itself stays authorized.
