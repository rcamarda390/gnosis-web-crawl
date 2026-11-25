---
title: "Advanced Trade REST Endpoints: Advanced Trade REST Endpoints (continued 6)"
category: general
audience: agent
tags: ["coinbase-advanced-trade"]
source_url: https://docs.cdp.coinbase.com/coinbase-app/advanced-trade-apis/rest-api
last_reviewed: 2026-11-25
verified_against: "docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25"
task: "Use Advanced Trade REST Endpoints: Advanced Trade REST Endpoints (continued 6)."
relates_to:
  - by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-rest-api.md
  - by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-rest-api-3.md
  - by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-rest-api-5.md
---

# Advanced Trade REST Endpoints

> Source: https://docs.cdp.coinbase.com/coinbase-app/advanced-trade-apis/rest-api · Verified against: docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Advanced Trade REST Endpoints: Advanced Trade REST Endpoints (continued 6).

## Advanced Trade REST Endpoints (continued 6)

> | public/get_historical_volatility | Historical volatility |
> | public/get_index_chart_data | Index price chart |
> | public/get_index_price | Current index price |
> | public/get_index_price_names | Index names |
> | public/get_instrument | One instrument |
> | public/get_instruments | Tradable instruments |
> | public/get_last_settlements_by_currency | Settlements for a currency |
> | public/get_last_settlements_by_instrument | Settlements for one instrument |
> | public/get_last_trades_by_currency | Public trades for a currency |
> | public/get_last_trades_by_currency_and_time | Public trades for a currency, time range |
> | public/get_last_trades_by_instrument | Public trades for one instrument |
> | public/get_last_trades_by_instrument_and_time | Public trades for one instrument, time range |
> | public/get_mark_price_history | 5-minute mark-price history |
> | public/get_order_book | Order book |
> | public/get_order_book_by_instrument_id | Order book by instrument ID |
> | public/get_supported_index_names | Supported index names |
> | public/get_time | Server time |
> | public/get_trade_volumes | 24h trade volumes |
> | public/get_tradingview_chart_data | Candle data for TradingView |
> | public/get_volatility_index_data | Volatility-index candles |
> | public/status | Locked currencies |
> | public/test | Connection test and server version |
> | public/ticker | 24h ticker |
>
> #### Notes
>
> \* Send JSON-RPC 2.0 in the request body. The method name goes in method.
> \* A JWT is not required, except on public/auth.
> \* These methods also run on the main WebSocket (wss://drb.coinbase.com/ws/api/v2). They are not available on the public streams host.
> \* Subscribe, unsubscribe, and heartbeat methods are WebSocket-only. See [WebSocket Endpoints](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-websocket-websocket-endpoints.md).
>
> \*\*\*
>
> ### Private
>
> The user's orders, fills, positions, portfolio, and Block RFQs.
>
> #### Endpoints
>

## Advanced Trade REST Endpoints (continued 7)

> | Endpoint | Description |
> | :- | :- |
> | private/buy | Place a buy order |
> | private/sell | Place a sell order |
> | private/edit | Edit an order |
> | private/edit_by_label | Edit an order by label |
> | private/cancel | Cancel one order |
> | private/cancel_by_label | Cancel orders by label |
> | private/cancel_all | Cancel all open orders |
> | private/cancel_all_by_currency | Cancel open orders for a currency |
> | private/cancel_all_by_currency_pair | Cancel open orders for a currency pair |
> | private/cancel_all_by_instrument | Cancel open orders for an instrument |
> | private/cancel_all_by_kind_or_type | Cancel open orders by kind or type |
> | private/close_position | Close a position |
> | private/get_open_orders | All open orders |
> | private/get_open_orders_by_currency | Open orders for a currency |
> | private/get_open_orders_by_instrument | Open orders for an instrument |
> | private/get_open_orders_by_label | Open orders by label |
> | private/get_order_state | One order |
> | private/get_order_state_by_label | Recent orders by label |
> | private/get_order_history_by_currency | Order history for a currency |
> | private/get_order_history_by_instrument | Order history for an instrument |
> | private/get_order_margin_by_ids | Initial margin for orders |
> | private/get_trigger_order_history | Trigger-order history |
> | private/get_user_trades_by_currency | Fills for a currency |
> | private/get_user_trades_by_currency_and_time | Fills for a currency, time range |
> | private/get_user_trades_by_instrument | Fills for an instrument |
> | private/get_user_trades_by_instrument_and_time | Fills for an instrument, time range |
> | private/get_user_trades_by_order | Fills for one order |
> | private/get_margins | Margin for a hypothetical order |
> | private/get_account_summaries | Account summaries by currency |
> | private/get_account_summary | Account summary for one currency |
> | private/get_position | Position for one instrument |
