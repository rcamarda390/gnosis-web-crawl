---
title: "Coinbase Advanced Trade API"
category: general
audience: agent
tags: ["coinbase-advanced-trade"]
source_url: https://docs.cdp.coinbase.com/api-reference/advanced-trade-api/rest-api/introduction
last_reviewed: 2026-11-25
verified_against: "docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25"
task: "Use Coinbase Advanced Trade API."
relates_to:
---

# Coinbase Advanced Trade API

> Source: https://docs.cdp.coinbase.com/api-reference/advanced-trade-api/rest-api/introduction · Verified against: docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Coinbase Advanced Trade API.

The Advanced Trade API is Coinbase's programmatic interface for \*\*spot crypto and derivatives\*\* — order entry and management, account and portfolio data, and real-time market data over REST and WebSocket.

## Spot & US Derivatives

Spot crypto and CFTC-regulated US futures.
\* Market, limit, stop-limit, bracket and attached take-profit/stop-loss orders.
\* Accounts, portfolios and converts on the same REST host as the order path.
\* The API is \*\*REST\*\* for request-response and \*\*WebSocket\*\* for market data and user streams.
> [card] [REST](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-rest-api.md)
>
> Order entry and management, accounts, portfolios, and market data over REST.
>
> Download the [OpenAPI spec](https://docs.cdp.coinbase.com/api-reference/advanced-trade-api/rest-api/advanced-trade-spec.yaml).
> [card] [WebSocket Streams](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-websocket-websocket-endpoints.md)
>
> Real-time market data and user order, position, and futures balance streams.
>
> Download the [AsyncAPI spec](https://docs.cdp.coinbase.com/api-reference/advanced-trade-api/advanced-trade-asyncapi.json).

## Global Derivatives

Advanced Trade Global Derivatives trade on a Deribit-powered gateway running on the Starbase platform. International derivatives moved there from INTX on October 1, 2026. If you are migrating an INTX integration, see the [Migration Overview](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-guides-derivatives-overview.md).
\* New native order types and features — trailing stops, market-limit orders and WebSocket order entry.
\* Deeper liquidity, lower-latency execution and a broader product set. Options and dated futures are not yet available through the gateway.
\* The gateway is \*\*JSON-RPC 2.0\*\* over both HTTP and WebSocket.
> [card] [REST](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-rest-api.md)
>
> JSON-RPC request-response over HTTP. Snapshots such as public/get_index_price.
>
> Download the [OpenAPI spec](https://docs.cdp.coinbase.com/api-reference/coinbase-deribit-app-api/adv-starbase-openapi.json).
> [card] [WebSocket](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-websocket-websocket-endpoints.md)
>
> Public market data on the public WebSocket. Order and user channels on the private WebSocket.
>
> Download the [AsyncAPI spec](https://docs.cdp.coinbase.com/api-reference/coinbase-deribit-app-api/adv-starbase-asyncapi.json).

## URLs

REST uses one URL for public and private methods.
| Venue | REST (public and private) |
| :- | :- |
| Spot and US Derivatives | https://api.coinbase.com/api/v3/brokerage |
| Global Derivatives | https://drb.coinbase.com/api/v2 |
WebSocket uses a public host and a private host.
| Venue | WebSocket public | WebSocket private |
| :- | :- | :- |
| Spot and US Derivatives | wss://advanced-trade-ws.coinbase.com | wss://advanced-trade-ws-user.coinbase.com |
| Global Derivatives | wss://streams.drb.coinbase.com/ws/api/v2 | wss://drb.coinbase.com/ws/api/v2 |
> [!NOTE]
>
> On Global Derivatives, HTTP methods also run on the private WebSocket. The public WebSocket is subscription-only.
