---
title: "Gateway Authentication"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/gateway-auth.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Gateway Authentication."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-gateway-auth-2.md
---

# Gateway Authentication

> Source: https://docs.getbifrost.ai/mcp/gateway-auth.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Gateway Authentication.

> How MCP clients authenticate to Bifrost's /mcp endpoint — virtual key headers or browser-based OAuth 2.1.

## Overview

When Bifrost acts as an [MCP Gateway](by-subject/bifrost/mcp/bifrost-mcp-gateway.md), external MCP clients connect to its /mcp endpoint. This page covers how those inbound clients authenticate to Bifrost.

There are two ways a client can present itself:

* Header credentials — a virtual key, API key, or session token sent as a request header. Simple to script, ideal for backend and machine-to-machine use.
* OAuth 2.1 — Bifrost acts as an OAuth authorization server, and the client connects through a browser consent flow, receiving a short-lived JWT. Ideal for interactive clients like Claude Desktop, Claude Code, or Cursor, where pasting a raw key into client config is awkward.

> [!NOTE]
>
> This page is about authenticating clients to Bifrost. For how Bifrost authenticates to upstream MCP servers it connects to, see the outbound [Authentication](by-subject/bifrost/mcp/bifrost-mcp-auth-overview.md) guides instead — that's the opposite direction.

## Authentication Modes

A single setting, mcp_server_auth_mode, controls which credential types /mcp accepts:

| Mode | Header credentials (VK / api-key / session) | Bifrost-issued JWT | Discovery endpoints |
| - | - | - | - |
| headers (default) | Accepted | — | Disabled |
| both | Accepted | Accepted | Enabled |
| oauth | Rejected | Accepted | Enabled |

* headers — /mcp accepts header credentials only. The OAuth surface is not served: the .well-known discovery endpoints and the issuance endpoints (/oauth2/register, /oauth2/authorize, /oauth2/token) all return 404.
* both — /mcp accepts header credentials and Bifrost-issued JWTs. Discovery is served so OAuth clients can connect.
* oauth — /mcp accepts Bifrost-issued JWTs only; header credentials are rejected.

A request must carry exactly one credential type. If an OAuth access token and a header credential (x-bf-vk, X-Api-Key, or a Bearer VK) arrive on the same request, Bifrost rejects it with a conflicting credentials error — even in both mode. both means either credential is accepted, not both at once.

> [!WARNING]
>
> In oauth mode, clients that authenticate with a virtual key or API key header can no longer reach /mcp. Use both if you need header and OAuth clients to coexist.

> [!WARNING]
>
> In oauth mode, /mcp accepts Bifrost-issued JWTs only, so callers cannot send their own identity-provider token to [Token Exchange (token_exchange)](by-subject/bifrost/mcp/bifrost-mcp-auth-token-exchange.md) MCP clients through it. On Enterprise with SSO, callers who connect in user mode still reach them: Bifrost exchanges the access token from that user's Bifrost sign-in. Virtual-key and session-mode tokens carry nothing to exchange. Use headers or both if callers send their identity-provider token directly.
