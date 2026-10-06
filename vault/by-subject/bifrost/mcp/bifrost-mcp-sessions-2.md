---
title: "MCP Sessions: Why `orphaned` and `needs_*` are different"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/sessions.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use MCP Sessions: Why `orphaned` and `needs_*` are different."
relates_to: ["bifrost-mcp-sessions", "bifrost-mcp-sessions-3"]
---

# MCP Sessions

> Source: https://docs.getbifrost.ai/mcp/sessions.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use MCP Sessions: Why `orphaned` and `needs_*` are different.

## Why `orphaned` and `needs_*` are different

Both look like "broken — make the user re-auth", but the remediation is different:

* **`needs_reauth` / `needs_update`** are caller-side problems. A fresh credential fixes them: re-authenticate for OAuth, resubmit for headers.
* **`orphaned`** is an access-control problem. The credential itself is fine; what's missing is the identity's *right to use this MCP through Bifrost*. Running a fresh OAuth flow or resubmitting headers would either produce a duplicate credential or land back in the same orphan state on the next reconcile. The actual fix is admin-side: re-add the VK to the MCP's allowlist, turn `AllowOnAllVirtualKeys` back on, or restore the user's access profile.

The UI hides the **Re-authenticate** / **Edit values** action on orphaned rows for exactly this reason.

***

## Actions

The action menu adapts to the row's `kind` and `status`. Orphaned and needs\_reauth rows are mutually exclusive with the action that wouldn't help — Bifrost doesn't surface no-op options.

### Re-authenticate (OAuth)

Available on `needs_reauth` OAuth token rows. Clicking it:

1. Mints a fresh consent flow against the same MCP client and identity
2. Redirects the browser to the upstream provider
3. On callback, replaces the dead credential in place — same row ID, status flips to `active`

The original identity (VK ID, user ID, or session ID) is preserved — re-auth doesn't let you re-bind to a different identity.

### Edit values (Headers)

Available on `active` and `needs_update` header credential rows. Clicking it:

1. Mints a fresh submission flow against the same MCP client and identity
2. Redirects the browser to the values form pre-populated with the names of currently-stored keys (values are never shown)
3. On submit, Bifrost runs a one-time upstream verify, replaces the credential in place, and flips status to `active`

### Complete authentication (Pending)

Available on pending flow rows. Just sends the user back to the auth URL (OAuth consent or headers submission depending on the flow's kind) so they can finish what they started.

### Revoke

Available on credential rows and on stale pending flows. Hard-deletes the row.

For pending OAuth flows, the corresponding flow row is removed first to close the race where an upstream callback could mint a brand-new token after revoke.

<Note>
  Bifrost does **not** call the upstream provider's `/revoke` endpoint when you click Revoke. Per-user OAuth doesn't store a per-server revocation endpoint, so revocation is local to Bifrost only. If you want the upstream provider to invalidate the token too, revoke it from the provider's dashboard (GitHub Settings → Authorized OAuth Apps, etc.). Per-user-headers credentials never call an upstream revoke — the headers are just stored values.
</Note>

***
