---
title: "MCP Authentication: How per-user auth works (lazy auth)"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/auth/overview.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use MCP Authentication: How per-user auth works (lazy auth)."
relates_to: ["bifrost-mcp-auth-overview", "bifrost-mcp-auth-overview-3"]
---

# MCP Authentication

> Source: https://docs.getbifrost.ai/mcp/auth/overview.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use MCP Authentication: How per-user auth works (lazy auth).

## How per-user auth works (lazy auth)

The same lazy-auth pattern applies to both `per_user_oauth` and `per_user_headers`, on both the **MCP Gateway** (`/mcp`) and the **LLM Gateway** (`/v1/chat/completions`):

1. The caller sends a request carrying an identity (header or SSO).
2. The LLM (or MCP client) asks to invoke a tool on a per-user MCP server.
3. Bifrost looks up an existing credential for `(identity, mcp_client)`:
   * **Found and `active`** → upstream call goes out transparently, result comes back.
   * **Missing or non-`active`** → Bifrost returns an `mcp_auth_required` payload with an inline URL. The tool is **not** executed.
4. The user opens the URL:
   * For `per_user_oauth`, it points at the upstream provider's authorize page (via a Bifrost consent screen).
   * For `per_user_headers`, it points at a Bifrost form where the user enters their header values.
5. On completion, Bifrost stores the credential against the caller's identity.
6. The next request executes the tool normally — no re-auth, no special handling.

<Frame>
  <img src="https://mintcdn.com/bifrost/XlPVYgXkIjrC4Czp/media/ui-mcp-per-user-auth-flow-lazy.svg?fit=max&auto=format&n=XlPVYgXkIjrC4Czp&q=85&s=f20a4db1d13b7f22d3ad46a98d075e21" alt="Per-user lazy auth — identity → tool call → auth URL → user submits → tool executes" width="980" height="620" data-path="media/ui-mcp-per-user-auth-flow-lazy.svg" />
</Frame>

The auth URL surfaces in two places:

* **LLM Gateway** — in the response's `extra_fields.mcp_auth_required` block, and embedded in the natural-language message so plain-text clients (curl, basic SDK wrappers) see it too.
* **MCP Gateway** — as a tool result message, so OAuth-capable MCP clients like Claude Code and Cursor see the URL inline in chat.

The `mcp_auth_required` payload carries a `kind` discriminator (`"oauth"` or `"headers"`) so SDKs can branch. Plain-text clients can just open the URL.

***

## Sessions and lifecycle

Every per-user credential — OAuth tokens and submitted headers — shows up on the **MCP Sessions** page. From there callers can:

* See the credential's status (`active`, `pending`, `orphaned`, `needs_reauth`, `needs_update`)
* **Re-authenticate** an OAuth row whose upstream token went stale
* **Edit values** on a header row when their key changes
* **Revoke** a credential outright

Bifrost also keeps credentials in sync with the VK ↔ MCP allowlist automatically: when an admin removes a VK's access to an MCP, the matching credentials flip to `orphaned` (invisible to runtime). When access is restored, the same rows reactivate. See [MCP Sessions](../sessions) for the full lifecycle.

***

## Next Steps

* [None](./none) — no upstream auth
* [Headers](./headers) — static admin headers
* [Per-User Headers](./per-user-headers)
* [OAuth 2.0](./oauth) — admin OAuth
* [Per-User OAuth](./per-user-oauth)
* [Token Exchange](./token-exchange) — each caller's identity token exchanged automatically (enterprise)
* [MCP Sessions](../sessions) — per-user credential lifecycle

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
