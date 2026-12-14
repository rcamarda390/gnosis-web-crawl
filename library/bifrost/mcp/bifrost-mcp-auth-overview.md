---
title: "MCP Authentication"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/auth/overview.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use MCP Authentication."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-auth-overview-2.md
---

# MCP Authentication

> Source: https://docs.getbifrost.ai/mcp/auth/overview.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use MCP Authentication.

> Pick the right auth type for your MCP servers. Bifrost supports None, Headers, OAuth 2.0, OAuth Client Credentials, AWS SigV4, Per-User OAuth, Per-User Headers, and Token Exchange.

## Overview

Authentication on MCP servers comes in two flavors:

* Server-level auth — a single shared credential the admin configures once. Every caller hits the upstream MCP server under the same identity.
* Per-user auth — each end-user supplies their own credential. Bifrost stores the credential against the caller's identity (Virtual Key, signed-in user, or asserted session ID) and reuses it on every later call.

Per-user auth applies to the HTTP connection type, because each call opens its own connection with the caller's credential. SSE and STDIO clients keep one connection for every caller (an SSE stream, a spawned subprocess), so they have no per-call auth model, and a per-user auth type on them is refused: the API answers 400, and a config.json client is skipped at boot with an error naming it.

## Auth types at a glance

| auth_type | Who authenticates | Credential shape | When to use |
| - | - | - | - |
| none | — | None | Public MCP servers, local STDIO tools that don't need a key |
| headers | Admin, once | Static HTTP headers | Shared API keys, bearer tokens, custom headers |
| per_user_headers | Each end-user, lazily | HTTP headers (per-user) | Per-user API keys, signed tokens, anything keyed to a person |
| oauth | Admin, once | OAuth 2.0 access token | Shared third-party service the whole team uses |
| client_credentials | Bifrost, as a registered client | OAuth 2.0 access token, no sign-in | Machine-to-machine servers that issue tokens to pre-registered clients |
| aws_sigv4 | Bifrost, with its AWS identity | AWS SigV4 signature on every request | AWS-hosted servers that require IAM, such as Amazon Bedrock AgentCore Gateway |
| per_user_oauth | Each end-user, lazily | OAuth 2.0 access token | Per-user services like Notion, GitHub, Sentry |
| token_exchange | Each caller, every call | Exchanged identity-provider token (never stored) | First-party/internal MCP servers that trust your identity provider |

→ Pick your auth type for the decision flow, or jump straight to a type:

## Auth types at a glance (cont. 1)

* [None](by-subject/bifrost/mcp/bifrost-mcp-auth-none.md) — no upstream auth
* [Headers](by-subject/bifrost/mcp/bifrost-mcp-auth-headers.md) — static admin headers
* [Per-User Headers](by-subject/bifrost/mcp/bifrost-mcp-auth-per-user-headers.md) — each user submits their own header values
* [OAuth 2.0](by-subject/bifrost/mcp/bifrost-mcp-auth-oauth.md) — admin OAuth with token refresh
* [OAuth Client Credentials](by-subject/bifrost/mcp/bifrost-mcp-auth-client-credentials.md) — Bifrost gets its own token with a pre-registered client, no sign-in
* [AWS SigV4](by-subject/bifrost/mcp/bifrost-mcp-auth-aws-sigv4.md) — Bifrost signs every request with the AWS identity it runs as
* [Per-User OAuth](by-subject/bifrost/mcp/bifrost-mcp-auth-per-user-oauth.md) — each user authenticates themselves
* [Token Exchange](by-subject/bifrost/mcp/bifrost-mcp-auth-token-exchange.md) — each caller's identity token is exchanged automatically (enterprise)
