---
title: "Token Exchange (On-Behalf-Of)"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/auth/token-exchange.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Token Exchange (On-Behalf-Of)."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-auth-token-exchange-2.md
---

# Token Exchange (On-Behalf-Of)

> Source: https://docs.getbifrost.ai/mcp/auth/token-exchange.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Token Exchange (On-Behalf-Of).

> Each caller's identity-provider token is exchanged for a short-lived token scoped to the upstream MCP server — delegated, per-call, no shared credential.

## Overview

auth_type: "token_exchange" lets each caller reach an upstream MCP server as themselves, without Bifrost storing a credential per user for that server. With the default (direct) profile, described on this page, on every tool call Bifrost takes the caller's own identity-provider (IdP) token and exchanges it, via [RFC 8693 Token Exchange](https://datatracker.ietf.org/doc/html/rfc8693) or the equivalent on-behalf-of grant, for a short-lived token scoped to that MCP server's audience. When the request carries no IdP token but was authenticated through the caller's own Bifrost sign-in, Bifrost exchanges the access token from that sign-in instead; see Identity requirements. The exchanged token is sent upstream; the caller's original token never is.

The [Cross App Access (id_jag) profile](by-subject/bifrost/mcp/bifrost-mcp-auth-cross-app-access.md) works differently: the subject is the user's SSO session rather than their access token, and the upstream server's own authorization server issues the token.

This is strictly delegated: there is no shared service-account fallback. A caller with neither an identity token nor a Bifrost sign-in of their own cannot use a token_exchange server. See Identity requirements.

> [!NOTE]
>
> Token exchange is available in Bifrost v2.0.0 and above.

> [!NOTE]
>
> Requires an enabled SCIM identity provider (enterprise). Token exchange runs against whichever IdP handles your SSO, using its token endpoint. See Prerequisites.

## Overview (cont. 1)

> [!WARNING]
>
> The /mcp gateway's own authentication mode is a separate, global setting from any MCP client's auth_type (see [Gateway Authentication → Authentication Modes](by-subject/bifrost/mcp/bifrost-mcp-gateway-auth.md)), and it decides how callers reach a token_exchange server through /mcp. In strict oauth mode, /mcp accepts only Bifrost-issued OAuth tokens, so a caller cannot send their own identity-provider token there. Callers who connect in user mode still reach token_exchange servers: Bifrost exchanges the access token from their Bifrost sign-in. Virtual-key and session-mode tokens carry nothing to exchange. Use headers or both if your callers send their identity-provider token to /mcp directly.

| | Per-User OAuth (per_user_oauth) | Token Exchange (token_exchange, direct profile) |
| - | - | - |
| Who authenticates | Each end-user, via a one-time browser consent | Nobody, per call: the caller's existing IdP token, or the access token from their Bifrost sign-in, is reused |
| Credential stored per user | Yes — an OAuth token row per (identity, mcp_client) | No — nothing is stored per caller; exchanged tokens are cached in memory only |
| Upstream server sees | The user's own OAuth grant to that specific service | A token minted by your IdP representing the caller |
| Best for | Third-party SaaS (Notion, GitHub, Sentry) that runs its own OAuth | First-party/internal MCP servers that trust your organization's IdP |
| Setup | Admin OAuth app registration per service | Audience + a dedicated IdP application per MCP server |

If the upstream MCP server doesn't trust your SCIM identity provider's issuer — most third-party SaaS services — direct token exchange cannot work there. If the service supports Okta Cross App Access, use the [Cross App Access (id_jag) profile](by-subject/bifrost/mcp/bifrost-mcp-auth-cross-app-access.md); otherwise use [Per-User OAuth](by-subject/bifrost/mcp/bifrost-mcp-auth-per-user-oauth.md).

## Overview (cont. 2)

This auth type is only valid for HTTP connections. It is refused on an SSE or STDIO client, because each call opens its own connection: the API answers 400, and a config.json client is skipped at boot with an error naming it.
