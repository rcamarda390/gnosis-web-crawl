---
title: "INTX Retail API Partners — Migration Guide: OAuth2 - Private Access Sequence"
category: general
audience: agent
tags: ["coinbase-advanced-trade"]
source_url: https://docs.cdp.coinbase.com/coinbase-app/advanced-trade-apis/guides/derivatives/intx-partners
last_reviewed: 2026-11-25
verified_against: "docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25"
task: "Use INTX Retail API Partners — Migration Guide: OAuth2 - Private Access Sequence."
relates_to:
  - by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-guides-derivatives-intx-partners.md
---

# INTX Retail API Partners — Migration Guide

> Source: https://docs.cdp.coinbase.com/coinbase-app/advanced-trade-apis/guides/derivatives/intx-partners · Verified against: docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use INTX Retail API Partners — Migration Guide: OAuth2 - Private Access Sequence.

## OAuth2 - Private Access Sequence

> [tab] HTTP
>
> OAuth2 HTTP authentication flow
>
> \* Retrieve an OAuth2 access token from POST login.coinbase.com/oauth2/token.
> \* It expires in 60 mins, use an unexpired OAuth2 access token with every public/auth call.
> \* You need to provide the Deribit access token on each private method call.
>
> For OAuth there are 2 separate refresh cycles:
>
> \* Refresh the Deribit access token every 15 minutes.
> \* Refresh the OAuth2 access token every 1 hour. POST login.coinbase.com/oauth2/token with grant_type=refresh_token and your refresh token; you get back a new access \*and\* refresh token.
> [tab] WebSocket
>
> OAuth2 WebSocket authentication flow
>
> \* Retrieve an OAuth2 access token from POST login.coinbase.com/oauth2/token.
> \* It expires in 60 mins, use an unexpired OAuth2 access token with every public/auth call.
> \* When you call public/auth that authorizes the websocket session, no return token is needed to access private methods.
>
> For OAuth there are 2 separate refresh cycles:
>
> \* Refresh the websockets authentication before it expires (\~50 minutes).
> \* Refresh the OAuth2 access token every 1 hour. POST login.coinbase.com/oauth2/token with grant_type=refresh_token and your refresh token; you get back a new access \*and\* refresh token.

## Notes

\* \*\*On WebSocket, the connection is the credential.\*\* public/auth returns no token — private method calls are authorized by the authenticated socket itself. Re-send public/auth on the same socket to extend. If the socket drops, you'll need to re-authenticate from scratch.
\* \*\*Request offline_access to get a refresh token (OAuth2).\*\* Coinbase only issues a refresh token if the offline_access scope was in your authorize request. Without it, the 1-hour access token cannot be refreshed and the user must re-authorize. See [OAuth2 scopes](https://docs.cdp.coinbase.com/coinbase-app/oauth2-integration/scopes.md) and [access & refresh tokens](https://docs.cdp.coinbase.com/coinbase-app/oauth2-integration/access-and-refresh-tokens.md).
\* \*\*CDP keys can use Ed25519 or ECDSA algorithms.\*\* Ed25519 is recommended and works with direct API calls. ECDSA keys are only required for legacy / third party SDKs.
\* \*\*Send public/auth as a POST so credentials stay out of the URL.\*\* Deribit accepts public/auth over both GET and POST; use POST so the CDP JWT or OAuth2 access token travels in the request body, not the query string — keeping it out of URLs, browser history, and access logs. See [OAuth2 security best practices](https://docs.cdp.coinbase.com/coinbase-app/oauth2-integration/security-best-practices.md).

## Migration Checklist

The INTX to Deribit migration steps:
\*\*1. Repoint base URLs\*\*
https://drb.coinbase.com/api/v2 (REST) and wss://drb.coinbase.com/ws/api/v2 (WebSocket).
\*\*2. Add the token-exchange call\*\*
public/auth with the coinbase_cdp or coinbase_oauth2 grant (see Authentication).
\*\*3. Restructure to JSON-RPC 2.0\*\*
{jsonrpc, method, params, id} envelope.
\*\*4. Re-map your endpoints\*\*
Replace each INTX REST path with its Deribit equivalent (see the [endpoint mapping](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-guides-derivatives-technical.md) in the Technical Migration Guide).
\*\*5. Update symbology\*\*
{BASE}-PERP-INTX → {BASE}_USDC-PERPETUAL (discover exact names via public/get_instruments).
\*\*6. Repoint production traffic\*\*
Move production traffic to the new gateway. The INTX endpoints no longer accept derivatives orders.

## Help

\* Further assistance — your Coinbase account manager.
\* Method-level API detail — the [Advanced Trade API reference](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-api-reference-advanced-trade-api-rest-api-introduction.md).
\* Best practices and detailed guides — [Deribit's documentation](https://docs.deribit.com/articles/order-management-best-practices).
