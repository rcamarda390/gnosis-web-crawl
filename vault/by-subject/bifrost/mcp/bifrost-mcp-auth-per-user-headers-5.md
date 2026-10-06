---
title: "Per-User Headers: End-user submission flow"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/auth/per-user-headers.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Per-User Headers: End-user submission flow."
relates_to: ["bifrost-mcp-auth-per-user-headers", "bifrost-mcp-auth-per-user-headers-4", "bifrost-mcp-auth-per-user-headers-6"]
---

# Per-User Headers

> Source: https://docs.getbifrost.ai/mcp/auth/per-user-headers.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Per-User Headers: End-user submission flow.

## End-user submission flow

When an end-user hits the inline-401 URL, they land on `/workspace/mcp-sessions/auth?flow=<id>&kind=headers`:

1. The page shows:
   * Which **MCP server** is asking for values
   * Which **identity** the resulting credential will be bound to (VK name, signed-in user, or session ID)
   * One input per **required header** name
   * Any **static admin headers** (names only) so the user knows what context their values will accompany
2. The user fills in values and clicks **Submit**
3. Bifrost runs a one-time upstream verify against the live MCP client config
4. On success, the credential is persisted; the user sees a "Headers saved" confirmation and can close the tab
5. On failure (bad key, upstream rejected), the page shows the error and offers **Retry**

<Frame>
  <img src="https://mintcdn.com/bifrost/XlPVYgXkIjrC4Czp/media/ui-mcp-per-user-headers-success.png?fit=max&auto=format&n=XlPVYgXkIjrC4Czp&q=85&s=d03c82f76922820c0b0aafb05592956d" alt="Per-user headers submission success state with a Headers saved confirmation message" width="3492" height="2366" data-path="media/ui-mcp-per-user-headers-success.png" />
</Frame>

***

## Identity modes

Same model as [Per-User OAuth](./per-user-oauth#identity-modes) — `user` > `vk` > `session`. A per-user-headers request with no identity is rejected with an inline-401 explaining the caller must send a VK, sign in, or set `x-bf-mcp-session-id`.

***

## Cross-gateway sharing

Header credentials are stored against an identity, not a gateway. The same identity reaching either gateway reuses the credential. See [Per-User OAuth — Cross-gateway sharing](./per-user-oauth#cross-gateway-token-sharing) — the model is identical.

***

## Lifecycle and sessions

Every per-user header credential shows up on the **MCP Sessions** page with one of these statuses:

| State | Badge | Meaning |
| - | - | - |
| `active` | Active | Credential present and usable. Bifrost attaches the stored values on every call. |
| `needs_update` | Needs update | Admin changed `per_user_header_keys`. Credential is preserved; user must resubmit to satisfy the new schema. |
| `orphaned` | Orphaned | The caller's VK lost access to this MCP (e.g. AP change). Credential preserved; auto-reactivates if access returns. |

From the sessions table the user can **Edit values** (mints a fresh submission flow against the same MCP/identity) or **Revoke** outright. See [MCP Sessions](../sessions) for the full lifecycle and the orphan/reactivate behavior on VK changes.

The client-level [admin discovery credential](#admin-discovery-credential) is deliberately excluded from this page: it is not an end-user credential, and it is managed from the client sheet instead.

***
