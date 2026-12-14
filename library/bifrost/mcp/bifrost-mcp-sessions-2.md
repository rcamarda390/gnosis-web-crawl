---
title: "MCP Sessions: Pending flow rows (Type = Pending)"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/sessions.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use MCP Sessions: Pending flow rows (Type = Pending)."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-sessions.md
  - by-subject/bifrost/mcp/bifrost-mcp-sessions-3.md
---

# MCP Sessions

> Source: https://docs.getbifrost.ai/mcp/sessions.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use MCP Sessions: Pending flow rows (Type = Pending).

## Pending flow rows (Type = Pending)

| State | Badge | Meaning |
| - | - | - |
| pending | Pending | An auth or submission URL was handed out but the user hasn't completed it yet. |

Pending rows expire on their own after a short window (15 minutes); expired flow rows are deleted by Bifrost's sweep worker — they don't linger as failed rows.

## Why orphaned and needs_* are different

Both look like "broken — make the user re-auth", but the remediation is different:

* needs_reauth / needs_update are caller-side problems. A fresh credential fixes them: re-authenticate for OAuth, resubmit for headers.
* orphaned is an access-control problem. The credential itself is fine; what's missing is the identity's *right to use this MCP through Bifrost*. Running a fresh OAuth flow or resubmitting headers would either produce a duplicate credential or land back in the same orphan state on the next reconcile. The actual fix is admin-side: re-add the VK to the MCP's allowlist, turn AllowOnAllVirtualKeys back on, or restore the user's access profile.

The UI hides the Re-authenticate / Edit values action on orphaned rows for exactly this reason.

## Actions

The action menu adapts to the row's kind and status. Orphaned and needs\_reauth rows are mutually exclusive with the action that wouldn't help — Bifrost doesn't surface no-op options.

Revoke and Refresh tools show only on rows you can act on. You can always act on your own sessions, the rows bound to your signed-in user; acting on another identity's rows needs permission to delete or change MCP gateway settings. The list marks your own rows with owned_by_caller: true.

## Re-authenticate (OAuth)

Available on needs_reauth OAuth token rows. Clicking it:

1. Mints a fresh consent flow against the same MCP client and identity
2. Redirects the browser to the upstream provider
3. On callback, replaces the dead credential in place — same row ID, status flips to active

The original identity (VK ID, user ID, or session ID) is preserved — re-auth doesn't let you re-bind to a different identity.

## Edit values (Headers)

Available on active and needs_update header credential rows. Clicking it:

1. Mints a fresh submission flow against the same MCP client and identity
2. Redirects the browser to the values form pre-populated with the names of currently-stored keys (values are never shown)
3. On submit, Bifrost runs a one-time upstream verify, replaces the credential in place, and flips status to active

## Refresh tools (Per-Caller Discovery)

Available on active OAuth token and header credential rows of a user or a virtual key, on a server with Per-Caller Discovery on. Clicking it discovers the caller's tools, prompts and resources again with the credential the row stores, without the caller signing in again, so tools the upstream server added since they signed in reach them. Every node serves the new discovery, and MCP clients connected to /mcp are told to list their tools again. The toast says how many tools the new discovery holds.

* A user's session can be refreshed only by that user. Refreshing a virtual key's session needs permission to change MCP gateway settings.
* If discovery fails, because the upstream is down or refuses the credential, the caller keeps the tools they had and the error is shown.
* Not offered while the server awaits admin verification, or on rows that need re-authentication or updated header values: do that first.

Over the API: POST /api/mcp/sessions/{id}/refresh, which answers with the new tool, prompt and resource counts. See [Per-Caller Discovery](by-subject/bifrost/mcp/bifrost-mcp-per-caller-discovery.md) for how callers' discoveries are made and when they are deleted.
