---
title: "Token Exchange (On-Behalf-Of): Identity requirements"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/auth/token-exchange.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Token Exchange (On-Behalf-Of): Identity requirements."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-auth-token-exchange.md
  - by-subject/bifrost/mcp/bifrost-mcp-auth-token-exchange-7.md
  - by-subject/bifrost/mcp/bifrost-mcp-auth-token-exchange-9.md
---

# Token Exchange (On-Behalf-Of)

> Source: https://docs.getbifrost.ai/mcp/auth/token-exchange.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Token Exchange (On-Behalf-Of): Identity requirements.

## Identity requirements

Unlike per-user OAuth and per-user headers, token exchange has no virtual-key-only path. Every call needs a subject to exchange: the caller's own validated identity-provider token, or the access token from the caller's own Bifrost sign-in. A virtual key alone establishes governance (budgets, rate limits, tool scoping) but carries nothing to exchange.

* Authorization: Bearer <IdP JWT>: validated against your SCIM identity provider, then used as the exchange subject.
* A dashboard SSO session (cookie): the access token from your sign-in is used automatically; no header needed.
* A [Bifrost Edge](by-subject/bifrost/edge/bifrost-edge-overview.md) or [Bifrost CLI](by-subject/bifrost/quickstart/bifrost-quickstart-cli-getting-started.md) session: the access token from your sign-in is used, including when a virtual key is attached to the request.
* A Bifrost-issued /mcp OAuth token in user mode (see [Identity modes at consent](by-subject/bifrost/mcp/bifrost-mcp-gateway-auth.md)): the access token from your sign-in is used.
* A virtual key alone (even one owned by a user), a virtual-key or session-mode /mcp OAuth token, or an API key: resolves identity and governance, but a tool call against a token_exchange server fails: subject_token_missing.
* An identity-provider token that fails validation: the tool call fails and names the rejected token; Bifrost does not fall back to your sign-in.

A token on the request always wins: Bifrost uses your sign-in only when the request carries no identity-provider token, and only for the user who signed in.

## Identity requirements (cont. 1)

The sign-in is your sign-in to Bifrost in the browser, the same one Bifrost Edge and Bifrost CLI sign-in go through. Bifrost exchanges its access token, never its ID token, and refreshes it when it has expired or is about to, using the refresh token from that sign-in (keep offline_access, the default, in your SSO login scopes). When none of your sign-ins can be refreshed any more (the refresh token expired or was revoked, or you signed out everywhere), tool calls fail saying your Bifrost sign-in has expired (see How it works for the message). Signing in again in the browser fixes it. Signing out of one browser ends only that sign-in, and tokens Bifrost already exchanged for you keep working until they expire.

Sending both an identity token and a virtual key is fine: [dual_credential_conflict_behavior](by-subject/bifrost/mcp/bifrost-mcp-gateway-auth.md) decides which one governance attributes the request to, while the identity token is used for the exchange either way.

> [!WARNING]
>
> Using a stored sign-in is the default. Before v2.4.0, calls from Bifrost Edge and Bifrost CLI sessions and /mcp user tokens with no identity-provider token failed with subject_token_missing. From v2.4.0 they succeed as long as the user is signed in, so make sure your processes account for this default. A dashboard session, a Bifrost Edge or Bifrost CLI session, or a Bifrost-issued /mcp user token, including a [Cross App Access](by-subject/bifrost/mcp/bifrost-mcp-auth-cross-app-access.md) token, is enough on its own to reach token_exchange servers as that user, within their tool permissions. Treat a stolen one as access to those servers too. Because Bifrost refreshes the sign-in itself, this keeps working after the original token expires, until the identity provider rejects the refresh, that sign-in is signed out, or it reaches 30 days. To cut a user off, delete them in Bifrost or remove their access to the MCP client.
