---
title: "MCP Sessions: Automatic reconciliation when VK / MCP access changes"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/sessions.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use MCP Sessions: Automatic reconciliation when VK / MCP access changes."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-sessions.md
  - by-subject/bifrost/mcp/bifrost-mcp-sessions-3.md
  - by-subject/bifrost/mcp/bifrost-mcp-sessions-5.md
---

# MCP Sessions

> Source: https://docs.getbifrost.ai/mcp/sessions.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use MCP Sessions: Automatic reconciliation when VK / MCP access changes.

## Automatic reconciliation when VK / MCP access changes

Bifrost keeps per-user credentials in sync with the VK ↔ MCP allowlist automatically. When the effective allowlist for a credential's identity changes, every affected row flips status without anyone having to click anything:

| Admin action | Effect on existing credentials |
| - | - |
| Toggle MCP AllowOnAllVirtualKeys off | Credentials for VKs without an explicit row flip to orphaned |
| Toggle MCP AllowOnAllVirtualKeys on | Orphaned rows whose only access path was this implicit grant flip back to active |
| Remove a VK from the MCP's vk_configs | (VK, MCP) credentials flip to orphaned (unless the VK also has implicit access) |
| Add a VK to the MCP's vk_configs | Orphaned (VK, MCP) credentials flip back to active |
| Remove an MCP from a VK's mcp_configs | (VK, MCP) credentials flip to orphaned (same join-table edit as the row above, viewed from the VK side) |
| Delete a VK | All vk-keyed credentials for that VK are hard-deleted; the (former) owner's user-keyed credentials reconcile against their remaining VKs |
| Delete a user | All user-keyed credentials for that user are hard-deleted (along with the user's VKs) |
| Delete an MCP client | All credentials (and pending flows) for that MCP are hard-deleted across every identity |

The "effective allowlist" Bifrost uses is explicit per-VK MCP configs ∪ MCPs with AllowOnAllVirtualKeys=true — same predicate as the runtime tool-allowance check.

Session-keyed credentials (rows where the identity is x-bf-mcp-session-id) are not subject to reconcile — they don't have an AP-model identity to evaluate. They are only deleted when their MCP client is deleted.

## What appears in the table

The table is scoped to the caller's identity:

* A signed-in admin sees rows visible under their VK / user ID — not every row in the system.
* A user authenticated only via a vk header sees rows for that VK.
* A caller asserting only x-bf-mcp-session-id sees rows for that session ID.

This is the same identity scoping that gates which auth URL a caller can complete: for user-mode flows, only the bound SSO user can finish the flow (anyone else gets a 403). VK-mode and session-mode flows treat the URL itself as the capability — see [Flow mode and access rules](by-subject/bifrost/mcp/bifrost-mcp-auth-overview.md) for the per-mode behavior.

When a credential and a pending flow exist for the same (identity, MCP) binding, only the credential row is shown. The flow row is suppressed to avoid duplicate-looking entries — it stays in the database until the user completes (and the row is consumed) or it expires.
