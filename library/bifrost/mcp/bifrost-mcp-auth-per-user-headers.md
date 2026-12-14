---
title: "Per-User Headers"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/auth/per-user-headers.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Per-User Headers."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-auth-per-user-headers-2.md
---

# Per-User Headers

> Source: https://docs.getbifrost.ai/mcp/auth/per-user-headers.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Per-User Headers.

> Each end-user submits their own HTTP headers (API key, signed token, tenant ID) for the MCP server. Lazy-auth model, no upstream OAuth required.

## Overview

> [!NOTE]
>
> Per-user headers is available in Bifrost v1.5.4 and above.

auth_type: "per_user_headers" lets each end-user supply their own HTTP headers for an upstream MCP server. The admin declares the header names that callers must fill in; each end-user submits their values the first time they hit the server. Bifrost stores one credential per (identity, mcp_client) and reuses it on every later call.

Use this when the upstream MCP server authenticates with per-user API keys, signed tokens, or any other static-shape credential — but does not offer OAuth (which would call for [Per-User OAuth](by-subject/bifrost/mcp/bifrost-mcp-auth-per-user-oauth.md)).

This auth type is valid for HTTP and OpenAPI connections. It is refused on an SSE or STDIO client, because each call opens its own connection: the API answers 400, and a config.json client is skipped at boot with an error naming it.

| | Headers (headers) | Per-User Headers (per_user_headers) |
| - | - | - |
| Who supplies values | Admin, once at setup | Each end-user, lazily |
| Where values live | MCP client config (encrypted) | Per-credential rows keyed by identity (encrypted) |
| Admin declares | Header names + values | Header names only (schema) |
| Identity required | No | Yes (VK, signed-in user, or session ID) |

> [!TIP]
>
> By default every caller sees the tool list the admin's sample values discovered. If the upstream server gives different keys different tools, turn on [Per-Caller Discovery](by-subject/bifrost/mcp/bifrost-mcp-per-caller-discovery.md) (HTTP connections only) so each caller sees the tools their own values reach.

## How it works

The lazy-auth model is identical to [Per-User OAuth](by-subject/bifrost/mcp/bifrost-mcp-auth-per-user-oauth.md) — the only difference is what the user is asked for at the consent page:

1. Caller sends a request with an identity (header or SSO).
2. The LLM (or MCP client) asks to invoke a tool on a per_user_headers server.
3. Bifrost looks up an existing credential for (identity, mcp_client):
   * Found and active → Bifrost attaches the stored header values and calls upstream.
   * Missing, orphaned, or needs_update → Bifrost returns an mcp_auth_required payload with an inline submit_url. The tool is not executed.
4. The user opens the URL, sees a Bifrost form listing the required header names, fills in values, and submits.
5. Bifrost runs a one-time upstream verify with the submitted values, then stores the credential.
6. The next request executes the tool normally.

The mcp_auth_required payload carries kind: "headers" so SDKs can branch on it. The natural-language message also embeds the URL so plain-text clients see it:

```text theme={null}
Authentication required for acme_api. Open this URL to submit the required headers: https://your-bifrost-domain.com/workspace/mcp-sessions/auth?flow=<flow-id>&kind=headers
```

VK and session-mode URLs may also carry a #t=<temp-token> fragment when [mcp_enable_temp_token_auth](by-subject/bifrost/mcp/bifrost-mcp-auth-overview.md) is turned on, letting anonymous browser visitors complete the form without a dashboard session (the fragment never reaches server logs). User-mode URLs never carry a temp token — visitors must complete SSO login first, and only the bound SSO user can finish the flow. See [Flow mode and access rules](by-subject/bifrost/mcp/bifrost-mcp-auth-overview.md).

Per-user headers submission landing page at /workspace/mcp-sessions/auth?flow=\<id>\&kind=headers, showing required header inputs
