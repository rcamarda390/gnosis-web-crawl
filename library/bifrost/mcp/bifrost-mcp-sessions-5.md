---
title: "MCP Sessions: Troubleshooting"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/sessions.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use MCP Sessions: Troubleshooting."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-sessions.md
  - by-subject/bifrost/mcp/bifrost-mcp-sessions-4.md
---

# MCP Sessions

> Source: https://docs.getbifrost.ai/mcp/sessions.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use MCP Sessions: Troubleshooting.

## Troubleshooting

> [accordion] A tool call fails with mcp_auth_required even though the user just authenticated
>
> Check the row status on the Sessions page:
>
> * Active but tool still failing → look at the access-token expiry. If it's past, Bifrost will refresh on the next call automatically (and, when the upstream cleanly rejects a call, force-refreshes and retries that call once inline). Transient refresh failures keep retrying silently; the row flips to needs_reauth only when the provider permanently rejects the refresh.
> * Orphaned → the caller's identity has lost access to this MCP client. Restore the VK assignment / toggle AllowOnAllVirtualKeys back on / fix the access profile; the row reactivates on next reconcile.
> * Needs re-auth → click Re-authenticate and complete the upstream flow.
> * Needs update (header rows) → click Edit values and resubmit on the form.

> [accordion] This authentication link is bound to a different user.
>
> You're trying to complete a user-mode flow that was minted for another signed-in user. The SSO identity that triggered the original mcp_auth_required is the only one Bifrost will accept on the auth page — forwarding the URL to a colleague doesn't work. Ask that user to open the link in their own browser, or trigger a fresh request yourself so a new flow is minted under your identity.
>
> VK-mode and session-mode flows don't surface this error — they treat the URL itself as the capability. See [Flow mode and access rules](by-subject/bifrost/mcp/bifrost-mcp-auth-overview.md).

> [accordion] This authentication flow has expired or been completed
>
> Pending flows have a 15-minute TTL. If the user took too long, the row is gone — trigger the action again to mint a fresh flow.

## Troubleshooting (cont. 1)

> [accordion] A re-auth attempt on an orphaned row does nothing useful
>
> That's by design. The Re-authenticate / Edit values action is hidden on orphaned rows. If you got there via a stale URL, the new credential would still be orphaned because the access constraint is admin-side. Restore access (re-assign the VK, toggle AllowOnAllVirtualKeys back on, fix the access profile) and the row reactivates automatically.

> [accordion] A credential I revoked came back on the next call
>
> You probably revoked the credential row while a pending flow was still in flight. The flow completed against the same (identity, MCP) binding and minted a fresh credential. Revoke now drops pending flows first to close this race; if you're still seeing it, also delete any Pending rows for the same MCP / identity from the table.

## Related

* [Per-User OAuth](by-subject/bifrost/mcp/bifrost-mcp-auth-per-user-oauth.md) — how OAuth tokens get into this table
* [Per-User Headers](by-subject/bifrost/mcp/bifrost-mcp-auth-per-user-headers.md) — how header credentials get into this table
* [Per-Caller Discovery](by-subject/bifrost/mcp/bifrost-mcp-per-caller-discovery.md) — the Discovery column, Refresh tools, and what deletes a caller's discovery
* [Server-level OAuth](by-subject/bifrost/mcp/bifrost-mcp-auth-oauth.md) — admin-side, not surfaced here
* [Tool Filtering](by-subject/bifrost/mcp/bifrost-mcp-filtering.md) — control which per-user tools a VK can call
