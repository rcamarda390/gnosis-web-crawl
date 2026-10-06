---
title: "Gateway Authentication"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/gateway-auth.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Gateway Authentication."
relates_to: ["bifrost-mcp-gateway-auth-2"]
---

# Gateway Authentication

> Source: https://docs.getbifrost.ai/mcp/gateway-auth.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Gateway Authentication.

> How MCP clients authenticate to Bifrost's /mcp endpoint — virtual key headers or browser-based OAuth 2.1.

## Overview

When Bifrost acts as an [MCP Gateway](./gateway), external MCP clients connect to its `/mcp` endpoint. This page covers how those **inbound clients authenticate to Bifrost**.

There are two ways a client can present itself:

* **Header credentials** — a virtual key, API key, or session token sent as a request header. Simple to script, ideal for backend and machine-to-machine use.
* **OAuth 2.1** — Bifrost acts as an OAuth authorization server, and the client connects through a browser consent flow, receiving a short-lived JWT. Ideal for interactive clients like Claude Desktop, Claude Code, or Cursor, where pasting a raw key into client config is awkward.

<Note>
  This page is about authenticating clients **to** Bifrost. For how Bifrost authenticates **to upstream MCP servers** it connects to, see the outbound [Authentication](./auth/overview) guides instead — that's the opposite direction.
</Note>

***

## Authentication Modes

A single setting, `mcp_server_auth_mode`, controls which credential types `/mcp` accepts:

| Mode | Header credentials (VK / api-key / session) | Bifrost-issued JWT | Discovery endpoints |
| - | - | - | - |
| `headers` (default) | Accepted | — | Disabled |
| `both` | Accepted | Accepted | Enabled |
| `oauth` | Rejected | Accepted | Enabled |

* **`headers`** — `/mcp` accepts header credentials only. The OAuth surface and `.well-known` discovery endpoints are not served.
* **`both`** — `/mcp` accepts header credentials **and** Bifrost-issued JWTs. Discovery is served so OAuth clients can connect.
* **`oauth`** — `/mcp` accepts Bifrost-issued JWTs only; header credentials are rejected.

A request must carry **exactly one** credential type. If an OAuth access token and a header credential (`x-bf-vk`, `X-Api-Key`, or a Bearer VK) arrive on the same request, Bifrost rejects it with a `conflicting credentials` error — even in `both` mode. `both` means either credential is accepted, not both at once.

<Warning>
  In `oauth` mode, clients that authenticate with a virtual key or API key header can no longer reach `/mcp`. Use `both` if you need header and OAuth clients to coexist.
</Warning>

<Warning>
  `oauth` mode also blocks [Token Exchange (`token_exchange`)](./auth/token-exchange) MCP clients: that auth type needs the caller's own identity-provider token to reach `/mcp`, but `oauth` mode accepts Bifrost-issued JWTs only and rejects everything else, including the caller's IdP token. Use `headers` or `both` for any deployment using `token_exchange`.
</Warning>

***

## How the OAuth Connect Flow Works

When `mcp_server_auth_mode` is `both` or `oauth`, Bifrost is a full OAuth 2.1 authorization server for the `/mcp` resource. A client that doesn't yet have a token discovers the server, registers itself, and walks the user through a browser consent step.

```mermaid theme={null}
sequenceDiagram
    participant C as MCP Client
    participant U as User (Browser)
    participant B as Bifrost

    C->>B: GET /mcp (no token)
    B-->>C: 401 + WWW-Authenticate (resource metadata URL)
    C->>B: GET /.well-known/oauth-protected-resource + authorization-server
    C->>B: POST /oauth2/register (Dynamic Client Registration)
    C->>U: Open /oauth2/authorize (PKCE) in browser
    U->>B: Consent page — choose identity
    B-->>U: Redirect with authorization code
    U-->>C: Code delivered to client redirect URI
    C->>B: POST /oauth2/token (code + PKCE verifier)
    B-->>C: access_token (JWT) + refresh_token
    C->>B: GET/POST /mcp (Authorization: Bearer <JWT>)
    B-->>C: Tools available
```

The flow follows current OAuth standards so off-the-shelf MCP clients work without custom code:

* **Protected resource metadata** (RFC 9728) — the `401` response points clients at the discovery documents.
* **Dynamic Client Registration** (RFC 7591) — clients self-register; no manual client setup.
* **PKCE** (S256) — public clients authenticate without a shared secret.
* **Resource indicators** (RFC 8707) — tokens are bound to the `/mcp` resource via the `aud` claim.

***
