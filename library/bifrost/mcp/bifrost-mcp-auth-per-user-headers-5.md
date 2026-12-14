---
title: "Per-User Headers: Lifecycle and sessions"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/auth/per-user-headers.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Per-User Headers: Lifecycle and sessions."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-auth-per-user-headers.md
  - by-subject/bifrost/mcp/bifrost-mcp-auth-per-user-headers-4.md
  - by-subject/bifrost/mcp/bifrost-mcp-auth-per-user-headers-6.md
---

# Per-User Headers

> Source: https://docs.getbifrost.ai/mcp/auth/per-user-headers.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Per-User Headers: Lifecycle and sessions.

## Lifecycle and sessions

Every per-user header credential shows up on the MCP Sessions page with one of these statuses:

| State | Badge | Meaning |
| - | - | - |
| active | Active | Credential present and usable. Bifrost attaches the stored values on every call. |
| needs_update | Needs update | Admin changed per_user_header_keys. Credential is preserved; user must resubmit to satisfy the new schema. |
| orphaned | Orphaned | The caller's VK lost access to this MCP (e.g. AP change). Credential preserved; auto-reactivates if access returns. |

From the sessions table the user can Edit values (mints a fresh submission flow against the same MCP/identity) or Revoke outright. See [MCP Sessions](by-subject/bifrost/mcp/bifrost-mcp-sessions.md) for the full lifecycle and the orphan/reactivate behavior on VK changes.

The client-level admin discovery credential is deliberately excluded from this page: it is not an end-user credential, and it is managed from the server's view sheet and actions menu instead.

## Admin discovery credential

> [!NOTE]
>
> A client with [Per-Caller Discovery](by-subject/bifrost/mcp/bifrost-mcp-per-caller-discovery.md) on keeps no admin discovery credential: the sample values only verify the connection, and each caller's tools are discovered with their own values. Nothing in this section applies to it.

The admin's sample values are retained as a client-level admin discovery credential (auth mode admin), whether they come with the create call (the Create dialog, or user_headers on POST /api/mcp/client) or through the verify-headers flow (the Verify dialog on a pending_verification client, or the endpoint directly). Keeping it is best effort on both paths: if storing it fails, the client stays verified and serves callers, and a later verify-headers call stores it. Its role is deliberately narrow:

* Tool-list refresh only. The periodic tool syncer uses it for a one-shot connect, tools/list, disconnect cycle on the client's tool sync interval, and an on-demand refresh (POST /api/mcp/client/{id}/refresh-tools) runs the same cycle with it. It is never used for end-user tool calls; those always run under the caller's own submitted values.
* Invisible on the sessions page. Admin credentials are excluded from [MCP Sessions](by-subject/bifrost/mcp/bifrost-mcp-sessions.md); they are managed from the server's view sheet and actions menu instead.

If the credential falls into needs_update (typically because per_user_header_keys changed), the server's state shows as needs_reauth in the servers table and on its view sheet. This is a display-level state: end-user credentials and tool calls keep working, only tool-list refresh pauses until an admin repairs it. A client created with inline user_headers on an earlier version has no admin row: its periodic sync fails and the client shows as unstable until an admin stores the credential with Refresh admin credential (below) or a verify-headers call.

## Admin discovery credential (cont. 1)

To repair it, open the server's actions menu (⋯) in the MCP Server Catalog and choose Refresh admin credential: the same sample-values dialog re-runs the upstream verify, re-discovers tools, and flips the credential back to active. The scriptable equivalent is another POST /api/mcp/client/{id}/verify-headers call with fresh sample values.

MCP Server Catalog with a per-user headers client in Needs Reauth state and Refresh admin credential highlighted in its actions menu
