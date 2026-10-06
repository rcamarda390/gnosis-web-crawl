---
title: "MCP Sessions: Troubleshooting"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/sessions.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use MCP Sessions: Troubleshooting."
relates_to: ["bifrost-mcp-sessions", "bifrost-mcp-sessions-3"]
---

# MCP Sessions

> Source: https://docs.getbifrost.ai/mcp/sessions.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use MCP Sessions: Troubleshooting.

## Troubleshooting

<AccordionGroup>
  <Accordion title="A tool call fails with `mcp_auth_required` even though the user just authenticated">
    Check the row status on the Sessions page:

    * **Active** but tool still failing → look at the access-token expiry. If it's past, Bifrost will refresh on the next call automatically (and, when the upstream cleanly rejects a call, force-refreshes and retries that call once inline). Transient refresh failures keep retrying silently; the row flips to `needs_reauth` only when the provider permanently rejects the refresh.
    * **Orphaned** → the caller's identity has lost access to this MCP client. Restore the VK assignment / toggle `AllowOnAllVirtualKeys` back on / fix the access profile; the row reactivates on next reconcile.
    * **Needs re-auth** → click **Re-authenticate** and complete the upstream flow.
    * **Needs update** (header rows) → click **Edit values** and resubmit on the form.
  </Accordion>

  <Accordion title="`This authentication link is bound to a different user.`">
    You're trying to complete a **user-mode** flow that was minted for another signed-in user. The SSO identity that triggered the original `mcp_auth_required` is the only one Bifrost will accept on the auth page — forwarding the URL to a colleague doesn't work. Ask that user to open the link in their own browser, or trigger a fresh request yourself so a new flow is minted under your identity.

    VK-mode and session-mode flows don't surface this error — they treat the URL itself as the capability. See [Flow mode and access rules](./auth/overview#flow-mode-and-access-rules).
  </Accordion>

  <Accordion title="`This authentication flow has expired or been completed`">
    Pending flows have a 15-minute TTL. If the user took too long, the row is gone — trigger the action again to mint a fresh flow.
  </Accordion>

## Troubleshooting (cont. 1)

  <Accordion title="A re-auth attempt on an orphaned row does nothing useful">
    That's by design. The Re-authenticate / Edit values action is hidden on orphaned rows. If you got there via a stale URL, the new credential would still be orphaned because the access constraint is admin-side. Restore access (re-assign the VK, toggle `AllowOnAllVirtualKeys` back on, fix the access profile) and the row reactivates automatically.
  </Accordion>

  <Accordion title="A credential I revoked came back on the next call">
    You probably revoked the credential row while a pending flow was still in flight. The flow completed against the same `(identity, MCP)` binding and minted a fresh credential. Revoke now drops pending flows first to close this race; if you're still seeing it, also delete any **Pending** rows for the same MCP / identity from the table.
  </Accordion>
</AccordionGroup>

***

## Related

* [Per-User OAuth](./auth/per-user-oauth) — how OAuth tokens get into this table
* [Per-User Headers](./auth/per-user-headers) — how header credentials get into this table
* [Server-level OAuth](./auth/oauth) — admin-side, not surfaced here
* [Tool Filtering](./filtering) — control which per-user tools a VK can call

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
