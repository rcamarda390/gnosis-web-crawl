---
title: "Advanced Trade WebSocket Endpoints: Advanced Trade WebSocket Endpoints (continued 2)"
category: general
audience: agent
tags: ["coinbase-advanced-trade"]
source_url: https://docs.cdp.coinbase.com/coinbase-app/advanced-trade-apis/websocket/websocket-endpoints
last_reviewed: 2026-11-25
verified_against: "docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25"
task: "Use Advanced Trade WebSocket Endpoints: Advanced Trade WebSocket Endpoints (continued 2)."
relates_to:
  - by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-websocket-websocket-endpoints.md
  - by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-websocket-websocket-endpoints-3.md
---

# Advanced Trade WebSocket Endpoints

> Source: https://docs.cdp.coinbase.com/coinbase-app/advanced-trade-apis/websocket/websocket-endpoints · Verified against: docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Advanced Trade WebSocket Endpoints: Advanced Trade WebSocket Endpoints (continued 2).

## Advanced Trade WebSocket Endpoints (continued 2)

> | [book.{instrument_name}.{interval}](https://docs.cdp.coinbase.com/api-reference/coinbase-deribit-app-api/websocket/orderbook/bookinstrument_nameinterval) | Order book |
> | [chart.trades.{instrument_name}.{resolution}](https://docs.cdp.coinbase.com/api-reference/coinbase-deribit-app-api/websocket/market-data/charttradesinstrument_nameresolution) | Chart / candle updates |
> | [deribit_price_index.{index_name}](https://docs.cdp.coinbase.com/api-reference/coinbase-deribit-app-api/websocket/market-data/deribit_price_indexindex_name) | Index price |
> | [deribit_price_ranking.{index_name}](https://docs.cdp.coinbase.com/api-reference/coinbase-deribit-app-api/websocket/market-data/deribit_price_rankingindex_name) | Index constituents ranking |
> | [deribit_price_statistics.{index_name}](https://docs.cdp.coinbase.com/api-reference/coinbase-deribit-app-api/websocket/market-data/deribit_price_statisticsindex_name) | 24h index statistics |
> | [deribit_volatility_index.{index_name}](https://docs.cdp.coinbase.com/api-reference/coinbase-deribit-app-api/websocket/market-data/deribit_volatility_indexindex_name) | Volatility index |
> | [estimated_expiration_price.{index_name}](https://docs.cdp.coinbase.com/api-reference/coinbase-deribit-app-api/websocket/market-data/estimated_expiration_priceindex_name) | Estimated expiration price |
> | [incremental_ticker.{instrument_name}](https://docs.cdp.coinbase.com/api-reference/coinbase-deribit-app-api/websocket/market-data/incremental_tickerinstrument_name) | Incremental ticker |
> | [instrument.creation.{kind}.{currency}](https://docs.cdp.coinbase.com/api-reference/coinbase-deribit-app-api/websocket/market-data/instrumentcreationkindcurrency) | Newly created instrument details |
> | [instrument.state.{kind}.{currency}](https://docs.cdp.coinbase.com/api-reference/coinbase-deribit-app-api/websocket/market-data/instrumentstatekindcurrency) | Instrument state |

## Advanced Trade WebSocket Endpoints (continued 3)

> | [markprice.options.{index_name}](https://docs.cdp.coinbase.com/api-reference/coinbase-deribit-app-api/websocket/market-data/markpriceoptionsindex_name) | Options mark price |
> | [perpetual.{instrument_name}.{interval}](https://docs.cdp.coinbase.com/api-reference/coinbase-deribit-app-api/websocket/market-data/perpetualinstrument_nameinterval) | Perpetual funding |
> | [platform_state](https://docs.cdp.coinbase.com/api-reference/coinbase-deribit-app-api/websocket/platform/platform_state) | Platform status |
> | [platform_state.public_methods_state](https://docs.cdp.coinbase.com/api-reference/coinbase-deribit-app-api/websocket/platform/platform_statepublic_methods_state) | Public-methods status |
> | [quote.{instrument_name}](https://docs.cdp.coinbase.com/api-reference/coinbase-deribit-app-api/websocket/market-data/quoteinstrument_name) | Top of book quote |
> | [ticker.{instrument_name}.{interval}](https://docs.cdp.coinbase.com/api-reference/coinbase-deribit-app-api/websocket/market-data/tickerinstrument_nameinterval) | Ticker |
> | [trades.{instrument_name}.{interval}](https://docs.cdp.coinbase.com/api-reference/coinbase-deribit-app-api/websocket/trades/tradesinstrument_nameinterval) | Public trades |
> | [trades.{kind}.{currency}.{interval}](https://docs.cdp.coinbase.com/api-reference/coinbase-deribit-app-api/websocket/trades/tradeskindcurrencyinterval) | Public trades by kind and currency |
>
> #### Notes
>
> \* Subscribe with public/subscribe. No authentication.
> \* Every public stream uses this host. Private channels are on the private URL below.
> \* HTTP methods such as public/get_index_price run on the main WebSocket only, not this host.
> \* Channel names such as quote.BTC-PERPETUAL go in params.channels on the subscribe call.
>
> \*\*\*
>
> ### Private
>
> The user's account events, orders, fills, positions, and portfolio updates.
>
> #### Private URL
>
> wss://drb.coinbase.com/ws/api/v2
>
> #### Endpoints
>
> | Endpoint | Description |
> | :- | :- |
