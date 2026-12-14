---
title: "Per-User Headers: Periodic tool sync"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/auth/per-user-headers.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Per-User Headers: Periodic tool sync."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-auth-per-user-headers.md
  - by-subject/bifrost/mcp/bifrost-mcp-auth-per-user-headers-5.md
---

# Per-User Headers

> Source: https://docs.getbifrost.ai/mcp/auth/per-user-headers.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Per-User Headers: Periodic tool sync.

## Periodic tool sync

Per-user clients hold no persistent upstream connection, but their tool list still refreshes on a schedule using the admin discovery credential. A client with [Per-Caller Discovery](by-subject/bifrost/mcp/bifrost-mcp-per-caller-discovery.md) on has no tool list of its own and does no periodic sync: each caller's tools are discovered again from their session instead (see [Keeping discoveries current](by-subject/bifrost/mcp/bifrost-mcp-per-caller-discovery.md)). The cadence follows the per-client tool_sync_interval (minutes, on the create/update API):

* Positive: sync every N minutes for this client
* 0 / unset: inherit the global mcp_tool_sync_interval client setting (minutes, default 10)
* Negative: disable periodic sync for this client

A failed sync keeps the existing tool set and retries on the next cycle. In config.json, the field also accepts duration strings such as "10m" (recommended); a bare number there is a legacy nanosecond value, unlike the API which takes minutes.

Every sync's result persists to the database (skipped when it's byte-identical to what's already stored), so a restart doesn't revert the tool list to whatever was discovered at the client's original bootstrap verification.

## Configuration reference

```json theme={null}
{
  "name": "acme_api",
  "connection_type": "http",
  "connection_string": "https://api.acme.example.com/mcp",
  "auth_type": "per_user_headers",
  "per_user_header_keys": ["X-API-Key", "X-Tenant-ID"],
  "headers": {
    "X-Region": "us-east-1"
  },
  "tools_to_execute": ["*"]
}
```

| Field | Type | Notes |
| - | - | - |
| auth_type | string | "per_user_headers" |
| per_user_header_keys | string[] | Required header names. Must be non-empty. |
| headers | map[string]EnvVar | Optional static admin headers. |
| user_headers | map[string]string | Create-only: admin sample values for the upstream verify, retained as the admin discovery credential. |

> [!NOTE]
>
> MCP client names cannot contain hyphens — Bifrost prefixes tools as <client>-<tool> and uses the hyphen to split the two halves at execution time.

## Troubleshooting

> [accordion] Verification failed on create
>
> The admin sample values you supplied (user_headers) didn't pass upstream auth. Double-check the value spelling (some upstreams care about prefixes like Bearer  or hex casing), then retry.

> [accordion] End-users see requires an identity even though they sent a VK
>
> The VK isn't resolving. Confirm the VK exists and the caller is sending it under one of x-bf-vk, Authorization: Bearer …, x-api-key, or x-goog-api-key. If you're behind a proxy that strips Authorization, switch the caller to x-bf-vk.

> [accordion] Headers submission flow has expired
>
> Pending submission flows have a 15-minute TTL. Trigger the original action again to mint a fresh flow.

> [accordion] Edit values on the sessions page does nothing
>
> Make sure Bifrost can build a public URL — if behind a proxy, set mcp_external_client_url so the redirect lands on the right host.

## Next Steps

* [Per-User OAuth](by-subject/bifrost/mcp/bifrost-mcp-auth-per-user-oauth.md) — when the upstream provides OAuth
* [Headers](by-subject/bifrost/mcp/bifrost-mcp-auth-headers.md) — when one admin key fits everyone
* [Per-Caller Discovery](by-subject/bifrost/mcp/bifrost-mcp-per-caller-discovery.md) — each caller sees the tools their own values reach
* [MCP Sessions](by-subject/bifrost/mcp/bifrost-mcp-sessions.md) — credential lifecycle, orphan/reactivate, revoke
* [MCP Gateway Mode](by-subject/bifrost/mcp/bifrost-mcp-overview.md) — expose Bifrost as an MCP server for Claude Code / Cursor
