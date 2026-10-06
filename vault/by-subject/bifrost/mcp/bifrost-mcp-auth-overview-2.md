---
title: "MCP Authentication: Server-level vs per-user (cont. 1)"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/auth/overview.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use MCP Authentication: Server-level vs per-user (cont. 1)."
relates_to: ["bifrost-mcp-auth-overview", "bifrost-mcp-auth-overview-3"]
---

# MCP Authentication

> Source: https://docs.getbifrost.ai/mcp/auth/overview.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use MCP Authentication: Server-level vs per-user (cont. 1).

## Server-level vs per-user (cont. 1)

Connection-state semantics describe a persistent upstream connection, so most of them only apply to server-level clients. Per-user clients don't maintain a persistent upstream connection between calls: each tool call resolves and uses the caller's credential on its own, with nothing held open between calls, so the dashboard links a per-user client to its [MCP Sessions](../sessions) rows instead of showing a connection state for it. Two lifecycle states are the exception: `pending_verification` appears for every auth type, and `needs_reauth` appears for `oauth`, `per_user_oauth`, `per_user_headers`, and `token_exchange`.

For the full connection-state table, connection-mode (sticky vs. per-call) matrix, and per-auth-type lifecycle walkthroughs, see **[Connections, States & Lifecycles →](../connections)**.

***

## Pick your auth type

```mermaid theme={null}
flowchart TD
    A[Does the MCP need any auth?] -->|No| N[Use 'none']
    A -->|Yes| B{Same credential for everyone?}
    B -->|Yes| C{OAuth 2.0 provider?}
    B -->|No, each user different| D{Does it trust your SCIM identity provider's issuer?}
    C -->|Yes| O[Use 'oauth']
    C -->|No, static headers| H[Use 'headers']
    D -->|Yes, first-party/internal server| TE[Use 'token_exchange']
    D -->|No| E{Upstream does OAuth?}
    E -->|Yes| PO[Use 'per_user_oauth']
    E -->|No, just per-user API keys| PH[Use 'per_user_headers']
```

A few common patterns:

* "We have one company GitHub App and everyone uses it" → `oauth`
* "We use a custom internal MCP with a bearer token" → `headers`
* "Each user connects to their own Notion workspace" → `per_user_oauth`
* "Each user has their own API key for an LLM provider's MCP wrapper" → `per_user_headers`
* "Our own internal MCP server trusts our workforce identity provider" → `token_exchange`

***

## Identity modes

Per-user auth keys every credential against an **identity**. The mode is derived from request context at lookup time, in priority order:

| Mode | How it's set | Notes |
| - | - | - |
| `user` | Bifrost's auth middleware populates `BifrostContextKeyUserID` (signed-in user via SSO), **or** the caller sends a VK that is owned by a user — Bifrost auto-promotes the VK's owner onto the context | Enterprise SSO and enterprise user-owned VKs only |
| `vk` | Caller sends `x-bf-vk` (or `Authorization: Bearer …` / `x-api-key` / `x-goog-api-key`) and the VK resolves but is **not** owned by a user | Typical non-enterprise pattern, or enterprise VKs that aren't tied to a person |
| `session` | Caller sends `x-bf-mcp-session-id: <any-opaque-value>` and re-sends the same value on later calls | Useful when there is no VK and no SSO |

Priority: `user` > `vk` > `session`. If multiple are present (e.g., a user-owned VK both resolves a VK ID **and** promotes a user ID), Bifrost picks the highest-priority and ignores the rest for credential lookup. This means a user-owned VK always lands in `user` mode — the credential and any auth flow are bound to the user, not the VK.

A per-user request **without any identity** is rejected — Bifrost returns an `mcp_auth_required` payload explaining that the caller must send a VK, sign in, or set `x-bf-mcp-session-id`.

***
