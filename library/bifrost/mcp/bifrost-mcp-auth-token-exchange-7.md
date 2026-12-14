---
title: "Token Exchange (On-Behalf-Of): How it works (cont. 1)"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/auth/token-exchange.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Token Exchange (On-Behalf-Of): How it works (cont. 1)."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-auth-token-exchange.md
  - by-subject/bifrost/mcp/bifrost-mcp-auth-token-exchange-6.md
  - by-subject/bifrost/mcp/bifrost-mcp-auth-token-exchange-8.md
---

# Token Exchange (On-Behalf-Of)

> Source: https://docs.getbifrost.ai/mcp/auth/token-exchange.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Token Exchange (On-Behalf-Of): How it works (cont. 1).

## How it works (cont. 1)

If the identity provider rejects the exchange (the caller's token is invalid, revoked, or the exchange application lacks permission for the audience), the tool call fails with a message naming the identity-provider error. If it rejects the access token from a Bifrost sign-in, Bifrost refreshes the sign-in once and retries the exchange once before failing. When the sign-in can no longer be refreshed, the tool call fails with:

```text theme={null}
Authentication required for <server>: this server uses your identity token, and your Bifrost sign-in has expired. Sign in to Bifrost again at <bifrost-url>, then retry.
```

There is no interactive flow to complete: the caller fixes their credential, or signs in to Bifrost again, and retries.

If the upstream MCP server rejects an exchanged token with 401 or 403, Bifrost discards it and exchanges again. A tool that is safe to retry is retried once with the new token. For one that is not, the error surfaces right away while the exchange runs in the background, so later calls use the new token once it succeeds. See [Auth failure recovery](by-subject/bifrost/mcp/bifrost-mcp-tool-execution.md).

## Verification

Bifrost needs to prove the exchange works once before serving traffic: exchange the admin's token, connect to the upstream server, and discover its tools. There is no manual token to paste: verification always runs as the signed-in admin. Bifrost exchanges the identity-provider token on the request or, when the request carries none, the access token from the admin's own Bifrost sign-in, refreshed first if needed. From the dashboard, it is always the sign-in.

* pending_verification — shown for a newly created or config.json-declared client with no discovered tools yet. Click Verify as me on the client sheet.
* needs_reauth — shown when the retained admin discovery credential (see below) has died and needs repair. Click Re-verify as me.

Both buttons call the same endpoint, POST /api/mcp/client/{id}/verify-exchange, with no request body.

Token exchange client sheet showing the Verify as me button in pending\_verification state

> [!NOTE]
>
> Verification requires an identity-authenticated session or request: an SSO dashboard session, or a request bearing your own IdP token. A request authenticated with an API key has nothing to exchange: verify-exchange returns 400 asking you to sign in with your identity provider, and a client created that way starts in pending_verification. If your sign-in has expired, verify-exchange returns 400 and creating the client returns 422, both asking you to sign in to Bifrost again. A rejected or failed exchange returns 422 with the identity-provider error.

## Admin discovery credential

The token exchanged during verification is retained as a client-level admin discovery credential, used only for periodic tool-list refresh and never for end-user tool calls, which always exchange the caller's own token or Bifrost sign-in. A client with [Per-Caller Discovery](by-subject/bifrost/mcp/bifrost-mcp-per-caller-discovery.md) on retains nothing: verification only checks the exchange, each caller's tools are discovered with their own exchanged token, and Re-verify as me has nothing to repair (verify-exchange returns 400 once the client is verified). It renews automatically via the refresh token your identity provider issues alongside the exchange, provided your configured scopes include offline_access (or your provider's equivalent).

Without a refresh token, the admin credential expires within its own lifetime and the client shows needs_reauth until an admin clicks Re-verify as me. End-user tool calls are unaffected either way — only the periodic tool-list refresh pauses.

Token exchange client sheet showing the needs\_reauth badge and the Re-verify as me repair button
