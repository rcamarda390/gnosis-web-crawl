---
title: "Token Exchange (On-Behalf-Of): How it works"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/auth/token-exchange.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Token Exchange (On-Behalf-Of): How it works."
relates_to: ["bifrost-mcp-auth-token-exchange", "bifrost-mcp-auth-token-exchange-5", "bifrost-mcp-auth-token-exchange-7"]
---

# Token Exchange (On-Behalf-Of)

> Source: https://docs.getbifrost.ai/mcp/auth/token-exchange.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Token Exchange (On-Behalf-Of): How it works.

## How it works

```mermaid theme={null}
sequenceDiagram
    participant U as Caller
    participant B as Bifrost
    participant I as Identity Provider
    participant M as Upstream MCP Server

    U->>B: Tool call, Authorization: Bearer <IdP token>
    B->>B: Cache lookup for (identity, mcp_client)
    alt cache miss
        B->>I: Exchange <IdP token> for audience
        I-->>B: Short-lived scoped token
    end
    B->>M: Tool call, Authorization: Bearer <exchanged token>
    M-->>B: Result
    B-->>U: Result
```

1. The caller sends a request carrying their own identity-provider token (`Authorization: Bearer <token>`), or an SSO dashboard session.
2. Bifrost checks its in-memory cache for an exchanged token already minted for this `(identity, mcp_client)` pair.
3. On a miss, Bifrost exchanges the caller's token at the identity provider's token endpoint, scoped to the client's configured `audience`.
4. The exchanged token is used on an ephemeral upstream connection for that call only — nothing about it is written to the database.
5. The cache holds the exchanged token until shortly before it expires, so repeat calls from the same caller don't re-exchange every time.

If the identity provider rejects the exchange (the caller's token is invalid, revoked, or the exchange application lacks permission for the audience), the tool call fails with a message naming the identity-provider error. There is no interactive flow to complete — the caller fixes their credential and retries.

***

## Verification

Bifrost needs to prove the exchange works once before serving traffic: exchange a sample token, connect to the upstream server, and discover its tools. There is no manual token to paste — **verification always runs as the signed-in admin**, using the admin's own identity-provider token (already present on their dashboard session or API request).

* **`pending_verification`** — shown for a newly created or `config.json`-declared client with no discovered tools yet. Click **Verify as me** on the client sheet.
* **`needs_reauth`** — shown when the retained admin discovery credential (see below) has died and needs repair. Click **Re-verify as me**.

Both buttons call the same endpoint, `POST /api/mcp/client/{id}/verify-exchange`, with no request body.

<img src="https://mintcdn.com/bifrost/WkUPYxwSKhZgfqKl/media/ui-mcp-token-exchange-verify.png?fit=max&auto=format&n=WkUPYxwSKhZgfqKl&q=85&s=ddc013ed7537f5a35c2ceb081177d900" alt="Token exchange client sheet showing the Verify as me button in pending_verification state" width="3492" height="2366" data-path="media/ui-mcp-token-exchange-verify.png" />

<Info>
  Verification requires an identity-authenticated session or request (SSO login, or a request bearing your own IdP token). An API-key-authenticated request has no identity token to exchange and verification fails with a message asking you to sign in with your identity provider first.
</Info>

## Admin discovery credential

The token exchanged during verification is retained as a client-level **admin discovery credential**, used only for periodic tool-list refresh — never for end-user tool calls, which always exchange the caller's own token. It renews automatically via the refresh token your identity provider issues alongside the exchange, provided your configured `scopes` include `offline_access` (or your provider's equivalent).

Without a refresh token, the admin credential expires within its own lifetime and the client shows **`needs_reauth`** until an admin clicks **Re-verify as me**. End-user tool calls are unaffected either way — only the periodic tool-list refresh pauses.

<img src="https://mintcdn.com/bifrost/WkUPYxwSKhZgfqKl/media/ui-mcp-token-exchange-repair.png?fit=max&auto=format&n=WkUPYxwSKhZgfqKl&q=85&s=6e92e8ffb2c646f2249a42c8b509217b" alt="Token exchange client sheet showing the needs_reauth badge and the Re-verify as me repair button" width="3492" height="2366" data-path="media/ui-mcp-token-exchange-repair.png" />

***
