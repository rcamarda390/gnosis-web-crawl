---
title: "Technical Migration Guide"
category: general
audience: agent
tags: ["coinbase-advanced-trade"]
source_url: https://docs.cdp.coinbase.com/coinbase-app/advanced-trade-apis/guides/derivatives/technical
last_reviewed: 2026-11-25
verified_against: "docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25"
task: "Use Technical Migration Guide."
relates_to:
  - by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-guides-derivatives-technical-2.md
---

# Technical Migration Guide

> Source: https://docs.cdp.coinbase.com/coinbase-app/advanced-trade-apis/guides/derivatives/technical · Verified against: docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Technical Migration Guide.

> Technical guide to trading Global Derivatives on Advanced Trade via the new Deribit-powered gateway
On October 1, 2026, Advanced Trade moved international derivatives from INTX onto a Deribit-powered gateway running on the Starbase platform. This guide maps an INTX integration onto the new gateway.
For the full API reference — all methods, parameters and schemas — see the [Advanced Trade API reference](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-api-reference-advanced-trade-api-rest-api-introduction.md).

## HTTP API

The new gateway is JSON-RPC 2.0 over HTTP (and WebSocket). Hosts are on the [API reference overview](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-api-reference-advanced-trade-api-rest-api-introduction.md).
These are the schema changes most likely to break an existing integration.
\* \*\*Envelope.\*\* Responses follow JSON-RPC: a top-level result or error object plus the request ID, not a bare REST body.
\* \*\*Numeric values.\*\* Send prices and sizes as JSON numbers, and expect them back as JSON numbers. This differs from the Coinbase spot API, which encodes decimals as decimal strings.
\* \*\*Order size.\*\* amount is in the base coin for spot, options, and linear instruments — including the USDC-settled perpetuals used here, so amount: 0.001 is 0.001 of the base coin. It is in USD only for inverse futures and inverse perpetuals. Pass contracts instead to specify contract units.
\* \*\*Client order ID.\*\* Carried in the label field, not a dedicated client-order-ID field. Unlike client_order_id today, label is not guaranteed unique, so don't rely on it as an idempotency key.
\* \*\*Instrument names.\*\* Instrument names replace the old symbol field and use a new format (see below).

## WebSocket API

\*\*WebSocket now supports full order entry.\*\* Use WebSocket for trading or event-driven flows — live market data and streams of your orders, positions, and portfolio.
> [!NOTE]
>
> Every JSON-RPC HTTP method can be sent on the main WebSocket. The public streams host is subscribe-only. Hosts are on the [API reference overview](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-api-reference-advanced-trade-api-rest-api-introduction.md).
\* \*\*Two hosts.\*\* Public market data is public/subscribe on the streams host. HTTP methods and authenticated order flow are on the main WebSocket. Authenticate by calling public/auth after connecting; the socket then stays authenticated, and you re-send public/auth on it before the session expires.
\* \*\*Subscriptions.\*\* Subscribe to channels by name. Market-data channels cover the order book, ticker, trades, and charts; private channels cover your orders, position changes, and portfolio.
\* \*\*Cancel on Disconnect (CoD).\*\* An opt-in safety mechanism: your orders auto-cancel if the connection drops.
\* \*\*Heartbeats.\*\* The server sends periodic test requests that your client must answer to keep the connection alive. You set the heartbeat interval from public/set_heartbeat.

## Symbology

| Product | Current | New gateway | Example |
| :- | :- | :- | :- |
| \*\*Perpetuals\*\* | {BASE}-PERP-INTX | {BASE}_USDC-PERPETUAL | BTC-PERP-INTX → BTC_USDC-PERPETUAL |
| \*\*Options\*\* (new) | — | {BASE}-{DDMMMYY}-{STRIKE}-{C/P} | BTC-25MAR26-100000-C |
| \*\*Dated futures\*\* (new) | — | {BASE}-{DDMMMYY} | BTC-12JUN26 |
Discover all tradable instruments via public/get_instruments, filtering by kind (future or option).

## Authentication

Keep your CDP API key. You do not need to create a separate trading account or key. Your derivatives traffic routes through the Coinbase gateway, and you authenticate with the same CDP API key you use today.
What changes is the auth flow. On the new gateway you exchange your key for a short-lived access token, then send that token with each private request.
| Aspect | Current API | New gateway |
| :- | :- | :- |
| \*\*Key management\*\* | CDP Portal | Unchanged — CDP Portal, as today |
| \*\*Auth flow (HTTP)\*\* | Sign every request | Exchange your credential once via public/auth, then carry the returned access token on each request |
| \*\*Auth flow (WebSocket)\*\* | Sign every request | Authenticate once via public/auth; the connection stays authenticated |
