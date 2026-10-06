---
title: "MCP Sessions"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/sessions.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use MCP Sessions."
relates_to: ["bifrost-mcp-sessions-2"]
---

# MCP Sessions

> Source: https://docs.getbifrost.ai/mcp/sessions.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use MCP Sessions.

> Inspect, re-authenticate, edit, and revoke per-user MCP credentials — both OAuth tokens and submitted header values.

## Overview

<Info>The MCP Sessions UI is available in **Bifrost v1.5.0-prerelease2 and above** (initial release), with per-user-headers support added in **v1.5.4**.</Info>

The **MCP Sessions** page is scoped to **per-user MCP authentications** — both **per-user OAuth tokens** and **per-user submitted headers**. Server-level [`headers`](./auth/headers) and [`oauth`](./auth/oauth) clients don't surface here; their credentials live on the MCP client config itself, not as per-caller rows. Per-user clients also hold one client-level **admin discovery credential** (used only to refresh the server's tool list) that deliberately never appears on this page; it is surfaced and repaired from the client sheet instead (see [Per-User OAuth](./auth/per-user-oauth#admin-discovery-credential) and [Per-User Headers](./auth/per-user-headers#admin-discovery-credential)).

Each row represents one of:

* A **completed credential** — OAuth token or stored header values, keyed to a specific identity (VK, signed-in user, or session ID)
* A **pending submission flow** — a consent / submission link the user hasn't yet completed

The table is **scoped to the caller's identity**: a signed-in admin sees rows visible under their VK / user ID; a caller authenticating only via `x-bf-vk` sees rows for that VK; etc.

<Frame>
  <img src="https://mintcdn.com/bifrost/XlPVYgXkIjrC4Czp/media/ui-mcp-sessions-table.png?fit=max&auto=format&n=XlPVYgXkIjrC4Czp&q=85&s=0045b9c195d7ae905d95103a7111b0c8" alt="MCP Sessions table with one row of each type and status" width="3492" height="2366" data-path="media/ui-mcp-sessions-table.png" />
</Frame>

***

## Columns

| Column | Notes |
| - | - |
| **MCP Client** | Server name; falls back to client ID if the server was renamed and not yet refreshed |
| **Type** | `OAuth` (token row), `Headers` (header credential row), or `Pending` (in-flight flow row) |
| **Bound to** | Identity column: user (with name when available), VK, or session ID |
| **Status** | One of the per-surface statuses below |
| **Access token expiry** | When the OAuth access token expires. `—` for header rows (no concept of access-token expiry) |
| **Created** | When the credential or flow was first opened |
| Action menu | Re-authenticate, Edit values, Complete authentication, Revoke — see [Actions](#actions) |

***

## Per-user OAuth (Type = `OAuth`)

| State | Badge | Meaning | What unblocks it |
| - | - | - | - |
| `active` | Active | Token is valid. Bifrost auto-refreshes via the refresh token at use time. | — |
| `needs_reauth` | Needs re-auth | Upstream credential is dead — refresh failed, or the user revoked the app at the provider. | Click **Re-authenticate** and complete the upstream flow. |
| `orphaned` | Orphaned | The identity lost access to this MCP (VK was removed from the MCP's allowlist, MCP turned off `AllowOnAllVirtualKeys`, etc.). Upstream token is still alive. | **Nothing** — automatic. If access is restored, the row flips back to `active` on the next reconcile. Re-auth would not help. |

## Per-user Headers (Type = `Headers`)

| State | Badge | Meaning | What unblocks it |
| - | - | - | - |
| `active` | Active | Header values present. Bifrost attaches them on every call. | — |
| `needs_update` | Needs update | The admin changed `per_user_header_keys` on the MCP client; the credential is missing one or more newly-required keys. | Click **Edit values** and resubmit on the form. |
| `orphaned` | Orphaned | Same as the OAuth equivalent — identity lost access to the MCP. | Automatic. Restore access (re-add VK assignment, toggle AllowOnAllVirtualKeys back on, etc.) and the row reactivates on next reconcile. |

## Pending flow rows (Type = `Pending`)

| State | Badge | Meaning |
| - | - | - |
| `pending` | Pending | An auth or submission URL was handed out but the user hasn't completed it yet. |

Pending rows expire on their own after a short window (15 minutes); expired flow rows are deleted by Bifrost's sweep worker — they don't linger as failed rows.
