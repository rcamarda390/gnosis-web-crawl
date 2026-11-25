---
title: "Advanced Trade WebSocket Endpoints"
category: general
audience: agent
tags: ["coinbase-advanced-trade"]
source_url: https://docs.cdp.coinbase.com/coinbase-app/advanced-trade-apis/websocket/websocket-endpoints
last_reviewed: 2026-11-25
verified_against: "docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25"
task: "Use Advanced Trade WebSocket Endpoints."
relates_to:
  - by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-websocket-websocket-endpoints-2.md
---

# Advanced Trade WebSocket Endpoints

> Source: https://docs.cdp.coinbase.com/coinbase-app/advanced-trade-apis/websocket/websocket-endpoints · Verified against: docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Advanced Trade WebSocket Endpoints.

> WebSocket channels for Advanced Trade across spot, US derivatives, and Global Derivatives.
Public and private channels use different hosts on each venue.
> [tab] Spot and US Derivatives
>
> > [card] [API Reference](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-api-reference-advanced-trade-api-websocket-heartbeats.md)
> >
> > Channel schemas, subscribe payloads, and examples.
>
> > [card] AsyncAPI spec
> >
> > Download the [AsyncAPI spec](https://docs.cdp.coinbase.com/api-reference/advanced-trade-api/advanced-trade-asyncapi.json).
>
> ### Public
>
> Public market data for spot crypto and US futures.
>
> #### Public URL
>
> wss://advanced-trade-ws.coinbase.com
>
> #### Endpoints
>
> | Endpoint | Description |
> | :- | :- |
> | [heartbeats](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-api-reference-advanced-trade-api-websocket-heartbeats.md) | Server pings every second so idle subscriptions stay open |
> | [candles](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-api-reference-advanced-trade-api-websocket-candles.md) | Product candles in five-minute buckets, updated every second |
> | [status](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-api-reference-advanced-trade-api-websocket-product-status.md) | Product and currency status on a preset interval |
> | [ticker](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-api-reference-advanced-trade-api-websocket-ticker.md) | Price updates on every match, batched during cascading matches |
> | [ticker_batch](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-api-reference-advanced-trade-api-websocket-ticker-batch.md) | Latest price every 5 seconds when it changes; no best bid or ask |
> | [level2](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-api-reference-advanced-trade-api-websocket-level2.md) | Order book snapshot and incremental updates |
> | [market_trades](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-api-reference-advanced-trade-api-websocket-market-trades.md) | Public trades, batched over the last 250 ms |
>
> #### Notes
>
> \* A JWT is not required.
> \* Most channels close within 60-90 seconds when no updates arrive. Subscribe to heartbeats to keep the connection open.

## Advanced Trade WebSocket Endpoints (continued 1)

> \* -USDC product IDs other than USDT-USDC and EURC-USDC return the same data as the matching -USD product.
>
> \*\*\*
>
> ### Private
>
> The user's open orders, positions, and US futures balances.
>
> #### Private URL
>
> wss://advanced-trade-ws-user.coinbase.com
>
> #### Endpoints
>
> | Endpoint | Description |
> | :- | :- |
> | [user](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-api-reference-advanced-trade-api-websocket-user.md) | The user's open orders and positions |
> | [futures_balance_summary](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-api-reference-advanced-trade-api-websocket-futures-balance-summary.md) | The user's US futures balances |
>
> #### Notes
>
> \* A CDP JWT is required. See [WebSocket authentication](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-websocket-websocket-authentication.md).
> \* The user channel is the only one that accepts -USDC product IDs.
> \* If advanced-trade-ws-user is your primary connection, use advanced-trade-ws as a failover.
> [tab] Global Derivatives
>
> > [card] [API Reference](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-api-reference-advanced-trade-api-rest-api-introduction.md)
> >
> > Hosts, specs, and the Global Derivatives stream playground.
>
> > [card] AsyncAPI spec
> >
> > Download the [AsyncAPI spec](https://docs.cdp.coinbase.com/api-reference/coinbase-deribit-app-api/adv-starbase-asyncapi.json).
>
> ### Public
>
> Public market data for options, futures, and perpetuals.
>
> #### Public URL
>
> wss://streams.drb.coinbase.com/ws/api/v2
>
> #### Endpoints
>
> | Endpoint | Description |
> | :- | :- |
> | [announcements](https://docs.cdp.coinbase.com/api-reference/coinbase-deribit-app-api/websocket/announcements/announcements) | Platform notices |
> | [book.{instrument_name}.{group}.{depth}.{interval}](https://docs.cdp.coinbase.com/api-reference/coinbase-deribit-app-api/websocket/orderbook/bookinstrument_namegroupdepthinterval) | Grouped order book |
