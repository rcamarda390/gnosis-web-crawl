---
title: "Per-User Headers: Admin discovery credential"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/auth/per-user-headers.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Per-User Headers: Admin discovery credential."
relates_to: ["bifrost-mcp-auth-per-user-headers", "bifrost-mcp-auth-per-user-headers-5", "bifrost-mcp-auth-per-user-headers-7"]
---

# Per-User Headers

> Source: https://docs.getbifrost.ai/mcp/auth/per-user-headers.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Per-User Headers: Admin discovery credential.

## Admin discovery credential

When admin verification runs through the `verify-headers` flow (the **Verify** dialog on a `pending_verification` client, or the endpoint directly), the sample values are retained as a client-level **admin discovery credential** (auth mode `admin`). Its role is deliberately narrow:

* **Tool-list refresh only.** The periodic tool syncer uses it for a one-shot connect, `tools/list`, disconnect cycle on the client's [tool sync interval](#periodic-tool-sync). It is **never** used for end-user tool calls; those always run under the caller's own submitted values.
* **Invisible on the sessions page.** Admin credentials are excluded from [MCP Sessions](../sessions); they are managed from the client sheet instead.

If the credential falls into `needs_update` (typically because `per_user_header_keys` changed), the client list projects a **`needs_reauth`** badge next to the client's **View sessions** link. This is a display-level state: end-user credentials and tool calls keep working, only tool-list refresh pauses until an admin repairs it. Clients created with inline `user_headers` before running `verify-headers` have no admin row and simply stay healthy (their tool list just cannot refresh periodically).

To repair it, open the client sheet and click **Update headers**: the same sample-values dialog re-runs the upstream verify, re-discovers tools, and flips the credential back to `active`. The scriptable equivalent is a repeat `POST /api/mcp/client/{id}/verify-headers` call, which is accepted while the admin credential sits in `needs_update` (any other repeat returns `409`).

<Frame>
  <img src="https://mintlify.s3.us-west-1.amazonaws.com/bifrost/media/ui-mcp-per-user-headers-admin-repair.png" alt="Per-user headers client sheet showing the needs_reauth badge next to View sessions and the Update headers button" />
</Frame>

## Periodic tool sync

Per-user clients hold no persistent upstream connection, but their tool list still refreshes on a schedule using the admin discovery credential. The cadence follows the per-client `tool_sync_interval` (minutes, on the create/update API):

* **Positive**: sync every N minutes for this client
* **`0` / unset**: inherit the global `mcp_tool_sync_interval` client setting (minutes, default 10)
* **Negative**: disable periodic sync for this client

A failed sync keeps the existing tool set and retries on the next cycle. In `config.json`, the field also accepts duration strings such as `"10m"` (recommended); a bare number there is a legacy nanosecond value, unlike the API which takes minutes.

Every sync's result persists to the database (skipped when it's byte-identical to what's already stored), so a restart doesn't revert the tool list to whatever was discovered at the client's original bootstrap verification.

***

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
| `auth_type` | string | `"per_user_headers"` |
| `per_user_header_keys` | `string[]` | Required header names. Must be non-empty. |
| `headers` | `map[string]EnvVar` | Optional static admin headers. |
| `user_headers` | `map[string]string` | **Create-only**: admin sample values for the upstream verify; not persisted on the create path. The [`verify-headers` flow](#admin-discovery-credential) retains its values as the admin discovery credential. |

<Note>
  MCP client names cannot contain hyphens — Bifrost prefixes tools as `<client>-<tool>` and uses the hyphen to split the two halves at execution time.
</Note>

***
