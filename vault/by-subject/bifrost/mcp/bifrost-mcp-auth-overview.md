---
title: "MCP Authentication"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/auth/overview.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use MCP Authentication."
relates_to: ["bifrost-mcp-auth-overview-2"]
---

# MCP Authentication

> Source: https://docs.getbifrost.ai/mcp/auth/overview.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use MCP Authentication.

> Pick the right auth type for your MCP servers. Bifrost supports None, Headers, OAuth 2.0, Per-User OAuth, Per-User Headers, and Token Exchange.

## Overview

Authentication on MCP servers comes in two flavors:

* **Server-level auth** — a single shared credential the admin configures once. Every caller hits the upstream MCP server under the same identity.
* **Per-user auth** — each end-user supplies their own credential. Bifrost stores the credential against the caller's identity (Virtual Key, signed-in user, or asserted session ID) and reuses it on every later call.

Per-user auth applies to the **HTTP** and **SSE** connection types. STDIO connections inherit their environment from the spawned subprocess and don't have a per-call auth model.

***

## Auth types at a glance

| `auth_type` | Who authenticates | Credential shape | When to use |
| - | - | - | - |
| `none` | — | None | Public MCP servers, local STDIO tools that don't need a key |
| `headers` | Admin, once | Static HTTP headers | Shared API keys, bearer tokens, custom headers |
| `per_user_headers` | Each end-user, lazily | HTTP headers (per-user) | Per-user API keys, signed tokens, anything keyed to a person |
| `oauth` | Admin, once | OAuth 2.0 access token | Shared third-party service the whole team uses |
| `per_user_oauth` | Each end-user, lazily | OAuth 2.0 access token | Per-user services like Notion, GitHub, Sentry |
| `token_exchange` | Each caller, every call | Exchanged identity-provider token (never stored) | First-party/internal MCP servers that trust your identity provider |

[→ Pick your auth type](#pick-your-auth-type) for the decision flow, or jump straight to a type:

* [None](./none) — no upstream auth
* [Headers](./headers) — static admin headers
* [Per-User Headers](./per-user-headers) — each user submits their own header values
* [OAuth 2.0](./oauth) — admin OAuth with token refresh
* [Per-User OAuth](./per-user-oauth) — each user authenticates themselves
* [Token Exchange](./token-exchange) — each caller's identity token is exchanged automatically (enterprise)

***

## Server-level vs per-user

| | Server-level (`headers`, `oauth`) | Per-user (`per_user_oauth`, `per_user_headers`) |
| - | - | - |
| Who authenticates | Admin, once at setup | Each end-user, lazily on first tool call |
| Token / key scope | Shared across all requests | Per-identity, per-MCP-server |
| Identity required | No | Yes — Virtual Key, signed-in user, or session ID |
| Where it lives | MCP client config (encrypted at rest) | A separate per-credential row keyed by identity |
| Cross-gateway | Yes | Yes — credential follows the identity |
| Sessions UI | Not surfaced | One row per (identity, MCP) on [MCP Sessions](../sessions) |
| Revoke | Edit / delete the MCP client | Per-row revoke or "edit values" from the sessions page |

Per-user auth requires every request to carry an identity. See [Identity modes](#identity-modes) below.

[Token Exchange](./token-exchange) (`token_exchange`) is a third shape that doesn't fit either column cleanly: like per-user auth, every caller reaches the upstream server under their own identity — but unlike `per_user_oauth` / `per_user_headers`, no credential is persisted per caller. Each tool call carries the caller's identity-provider token, and Bifrost exchanges it on a cache miss (with a short in-memory cache), so there's no consent step, no Sessions UI row, and no per-user revoke step — offboarding a user at the identity provider is reflected within the token's cached lifetime (up to 5 minutes, or the identity provider's own token expiry if shorter), not instantly. It requires identity authentication on every request; a virtual key alone is not sufficient.
