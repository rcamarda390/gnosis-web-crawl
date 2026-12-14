---
title: "Overview: Per-User Auth on the Gateway"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/overview.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Overview: Per-User Auth on the Gateway."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-overview.md
  - by-subject/bifrost/mcp/bifrost-mcp-overview-8.md
  - by-subject/bifrost/mcp/bifrost-mcp-overview-10.md
---

# Overview

> Source: https://docs.getbifrost.ai/mcp/overview.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Overview: Per-User Auth on the Gateway.

## Per-User Auth on the Gateway

When at least one upstream MCP server is configured with per_user_oauth or per_user_headers, the /mcp endpoint serves per-user credentials lazily, keyed to the inbound caller's identity. How that identity is established depends on the [gateway auth mode](by-subject/bifrost/mcp/bifrost-mcp-gateway-auth.md): in the default headers mode, clients identify themselves via headers (below); in both / oauth mode, a Bifrost-issued JWT carries the identity instead.

In headers mode, inbound MCP clients identify themselves via headers:

* x-bf-vk: <vk> (or Authorization: Bearer <vk> / x-api-key: <vk> / x-goog-api-key: <vk>) — VK-mode identity
* x-bf-mcp-session-id: <opaque-string> — session-mode identity (client-asserted, must be re-sent on every call)
* Enterprise SSO — user-mode identity, attached automatically by the auth middleware

When a tool call hits an MCP server the caller hasn't authenticated against, Bifrost returns an mcp_auth_required tool result with an inline URL the user must visit. The payload carries a kind discriminator:

* kind: "oauth" → authorize_url points at the upstream provider's consent page (via a Bifrost intermediate)
* kind: "headers" → submit_url points at a Bifrost form where the user enters their header values

The natural-language message also embeds the URL so plain-text MCP clients (curl, basic SDK wrappers) see it without having to parse the structured payload. Once the user completes the URL action, Bifrost stores the credential against the caller's identity and the next tool call executes normally.

Who can open and complete that URL depends on the flow's identity mode (frozen when the URL is minted):

## Per-User Auth on the Gateway (cont. 1)

* User-mode flows require the bound SSO user — anyone else opening the URL gets a 403. User-owned VKs auto-promote to user-mode.
* VK-mode and session-mode flows are openable by anyone holding the URL. By default they still require a Bifrost dashboard session in the browser; turn on [mcp_enable_temp_token_auth](by-subject/bifrost/mcp/bifrost-mcp-auth-overview.md) to let anonymous browsers complete them via a short-lived #t=<temp-token> URL fragment.

See [Flow mode and access rules →](by-subject/bifrost/mcp/bifrost-mcp-auth-overview.md) for the full per-mode behavior.

> [!NOTE]
>
> In the default headers [auth mode](by-subject/bifrost/mcp/bifrost-mcp-gateway-auth.md), Claude Code may proactively POST /oauth2/register (RFC 7591 DCR) on claude mcp add and log SDK auth failed: … — discovery and registration aren't served in that mode, so the probe has no endpoint to hit. The /mcp connection itself still works. In both / oauth mode the probe is handled by Bifrost's authorization server and the message doesn't appear. See the [Claude Code bug report](https://github.com/anthropics/claude-code/issues/46640) for context.

See [Per-User OAuth →](by-subject/bifrost/mcp/bifrost-mcp-auth-per-user-oauth.md) and [Per-User Headers →](by-subject/bifrost/mcp/bifrost-mcp-auth-per-user-headers.md) for the full flows and identity options, and [MCP Sessions →](by-subject/bifrost/mcp/bifrost-mcp-sessions.md) for managing the resulting credentials.
