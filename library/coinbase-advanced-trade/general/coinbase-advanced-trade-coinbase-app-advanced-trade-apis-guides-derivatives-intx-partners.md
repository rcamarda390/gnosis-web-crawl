---
title: "INTX Retail API Partners — Migration Guide"
category: general
audience: agent
tags: ["coinbase-advanced-trade"]
source_url: https://docs.cdp.coinbase.com/coinbase-app/advanced-trade-apis/guides/derivatives/intx-partners
last_reviewed: 2026-11-25
verified_against: "docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25"
task: "Use INTX Retail API Partners — Migration Guide."
relates_to:
  - by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-guides-derivatives-intx-partners-2.md
---

# INTX Retail API Partners — Migration Guide

> Source: https://docs.cdp.coinbase.com/coinbase-app/advanced-trade-apis/guides/derivatives/intx-partners · Verified against: docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use INTX Retail API Partners — Migration Guide.

> This is the migration guide for existing Coinbase INTX partners.

## Summary

Coinbase moved international derivatives off INTX onto Deribit-backed endpoints on October 1, 2026. INTX derivatives trading through the Advanced Trade API has ended, so your integration must use the new endpoints to trade.
You already authenticate with Coinbase CDP API keys or OAuth2, and those credentials carry over unchanged — no new keys to issue, no new end-user consent. To migrate, repoint to the new endpoints and add a single public/auth token-exchange call. The protocol moves from INTX REST to JSON-RPC 2.0 over HTTP and WebSocket.
The [Technical Migration Guide](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-guides-derivatives-technical.md) is the full reference — protocol, base URLs, symbology, order types, and endpoint mapping. This guide covers what's specific to you as an INTX partner.

## What changes

| Area | INTX (retired) | Deribit-backed gateway |
| :- | :- | :- |
| \*\*Where you trade\*\* | Coinbase INTX | New Coinbase Deribit-backed endpoints |
| \*\*Protocol\*\* | REST | JSON-RPC 2.0 (over HTTP and WebSocket) |
| \*\*Auth credentials\*\* | CDP API key (JWT) or Coinbase OAuth2 | Same credentials, preserved via a token-exchange step |
| \*\*WebSocket\*\* | Market data only | Full order lifecycle over WebSocket |
### Endpoints and URLs
The new surface speaks JSON-RPC 2.0 over both HTTP and WebSocket. WebSocket is the recommended transport for trading.
| Surface | INTX (retired) | Coinbase Deribit-backed |
| :- | :- | :- |
| \*\*REST\*\* | https://api.coinbase.com/api/v3/brokerage/intx/ | https://drb.coinbase.com/api/v2 |
| \*\*WebSocket\*\* | wss://advanced-trade-ws.coinbase.com (market data only) | wss://drb.coinbase.com/ws/api/v2 |
One endpoint serves both trading and market data on the new surface, unlike INTX where market data is a separate socket.

## Authentication

Your users authenticate with their existing Coinbase credentials — either a CDP API key or OAuth2 — by calling public/auth to obtain a Deribit access token (HTTP) or an authenticated session (WebSocket). No new credentials, no new end-user consent.
\*\*Tokens\*\* — the following tokens are used in the authentication flows:
| Token | What it is | Issued by | Lifetime | Reference |
| :- | :- | :- | :- | :- |
| cdp jwt | short-lived JWT signed with the user's CDP API key | you, signed locally | \~120s | [API key auth](https://docs.cdp.coinbase.com/coinbase-app/authentication-authorization/api-key-authentication.md) |
| oauth2 access token | the user's Coinbase OAuth2 access token | POST login.coinbase.com/oauth2/token | 1 hour | [Access & refresh tokens](https://docs.cdp.coinbase.com/coinbase-app/oauth2-integration/access-and-refresh-tokens.md) |
| deribit access token | Deribit bearer token from public/auth, HTTP only; on WebSocket the socket itself is authenticated (no token) | Deribit public/auth | \~15m (HTTP) · \~50m session (WS) | [Deribit API docs](https://docs.deribit.com) |
> [!NOTE]
>
> \*\*Authenticate over the transport you will use:\*\* an HTTP token cannot authenticate a WebSocket, and vice versa.

## API Keys - Private Access Sequence

> [tab] HTTP
>
> CDP API key HTTP authentication flow
>
> \* You create a JWT, no round-trip to Coinbase. See [creating a JWT](https://docs.cdp.coinbase.com/coinbase-app/authentication-authorization/api-key-authentication.md#generating-a-jwt).
> \* It lasts only \~120s, use a fresh JWT for every public/auth call.
> \* You need to provide the Deribit access token on each private method call.
> \* Refresh the Deribit access token every 15 minutes.
> [tab] WebSocket
>
> CDP API key WebSocket authentication flow
>
> \* You create a JWT, no round-trip to Coinbase. See [creating a JWT](https://docs.cdp.coinbase.com/coinbase-app/authentication-authorization/api-key-authentication.md#generating-a-jwt).
> \* It lasts only \~120s, use a fresh JWT for every public/auth call.
> \* When you call public/auth that authorizes the websocket session, no return token is needed to access private methods.
> \* Refresh the websockets authentication before it expires (\~50 minutes).
