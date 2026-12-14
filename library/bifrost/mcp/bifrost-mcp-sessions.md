---
title: "MCP Sessions"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/sessions.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use MCP Sessions."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-sessions-2.md
---

# MCP Sessions

> Source: https://docs.getbifrost.ai/mcp/sessions.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use MCP Sessions.

> Inspect, re-authenticate, edit, and revoke per-user MCP credentials — both OAuth tokens and submitted header values.

## Overview

> [!NOTE]
>
> The MCP Sessions UI is available in Bifrost v1.5.0-prerelease2 and above (initial release), with per-user-headers support added in v1.5.4.

The MCP Sessions page is scoped to per-user MCP authentications — both per-user OAuth tokens and per-user submitted headers. Server-level [headers](by-subject/bifrost/mcp/bifrost-mcp-auth-headers.md) and [oauth](by-subject/bifrost/mcp/bifrost-mcp-auth-oauth.md) clients don't surface here; their credentials live on the MCP client config itself, not as per-caller rows. Per-user clients also hold one client-level admin discovery credential (used only to refresh the server's tool list) that deliberately never appears on this page; it is surfaced and repaired from the client sheet instead (see [Per-User OAuth](by-subject/bifrost/mcp/bifrost-mcp-auth-per-user-oauth.md) and [Per-User Headers](by-subject/bifrost/mcp/bifrost-mcp-auth-per-user-headers.md)).

Each row represents one of:

* A completed credential — OAuth token or stored header values, keyed to a specific identity (VK, signed-in user, or session ID)
* A pending submission flow — a consent / submission link the user hasn't yet completed

The table is scoped to the caller's identity: a signed-in admin sees rows visible under their VK / user ID; a caller authenticating only via x-bf-vk sees rows for that VK; etc.

MCP Sessions table with one row of each type and status

## Columns

| Column | Notes |
| - | - |
| MCP Client | Server name; falls back to client ID if the server was renamed and not yet refreshed |
| Type | OAuth (token row), Headers (header credential row), or Pending (in-flight flow row) |
| Bound to | Identity column: user (with name when available), VK, or session ID |
| Status | One of the per-surface statuses below |
| Access token expiry | When the OAuth access token expires. — for header rows (no concept of access-token expiry) |
| Discovery | On a server with Per-Caller Discovery on, what Bifrost discovered with this credential and when, such as 3 tools · 1 prompt · 2 resources, discovered 4 min ago. Not yet while a sign-in is pending, or until the caller connects after signing in. Shared on a server without Per-Caller Discovery, whose one discovery every caller uses. - for a credential that needs action (its discovery was deleted with it) or a session-bound one, which keeps none |
| Created | When the credential or flow was first opened |
| Action menu | Re-authenticate, Edit values, Refresh tools, Complete authentication, Revoke — see Actions |

## Per-user OAuth (Type = OAuth)

| State | Badge | Meaning | What unblocks it |
| - | - | - | - |
| active | Active | Token is valid. Bifrost auto-refreshes via the refresh token at use time. | — |
| needs_reauth | Needs re-auth | Upstream credential is dead — refresh failed, or the user revoked the app at the provider. | Click Re-authenticate and complete the upstream flow. |
| orphaned | Orphaned | The identity lost access to this MCP (VK was removed from the MCP's allowlist, MCP turned off AllowOnAllVirtualKeys, etc.). Upstream token is still alive. | Nothing — automatic. If access is restored, the row flips back to active on the next reconcile. Re-auth would not help. |

## Per-user Headers (Type = Headers)

| State | Badge | Meaning | What unblocks it |
| - | - | - | - |
| active | Active | Header values present. Bifrost attaches them on every call. | — |
| needs_update | Needs update | The admin changed per_user_header_keys on the MCP client; the credential is missing one or more newly-required keys. | Click Edit values and resubmit on the form. |
| orphaned | Orphaned | Same as the OAuth equivalent — identity lost access to the MCP. | Automatic. Restore access (re-add VK assignment, toggle AllowOnAllVirtualKeys back on, etc.) and the row reactivates on next reconcile. |
