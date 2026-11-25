---
title: "Advanced Trade WebSocket Endpoints: Advanced Trade WebSocket Endpoints (continued 4)"
category: general
audience: agent
tags: ["coinbase-advanced-trade"]
source_url: https://docs.cdp.coinbase.com/coinbase-app/advanced-trade-apis/websocket/websocket-endpoints
last_reviewed: 2026-11-25
verified_against: "docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25"
task: "Use Advanced Trade WebSocket Endpoints: Advanced Trade WebSocket Endpoints (continued 4)."
relates_to:
  - by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-websocket-websocket-endpoints.md
  - by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-websocket-websocket-endpoints-2.md
  - by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-websocket-websocket-endpoints-4.md
---

# Advanced Trade WebSocket Endpoints

> Source: https://docs.cdp.coinbase.com/coinbase-app/advanced-trade-apis/websocket/websocket-endpoints · Verified against: docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Advanced Trade WebSocket Endpoints: Advanced Trade WebSocket Endpoints (continued 4).

## Advanced Trade WebSocket Endpoints (continued 4)

> | [user.access_log](https://docs.cdp.coinbase.com/api-reference/coinbase-deribit-app-api/websocket/user/useraccess_log) | Account access events |
> | [user.changes.{instrument_name}.{interval}](https://docs.cdp.coinbase.com/api-reference/coinbase-deribit-app-api/websocket/user/userchangesinstrument_nameinterval) | Order and position changes, one instrument |
> | [user.changes.{kind}.{currency}.{interval}](https://docs.cdp.coinbase.com/api-reference/coinbase-deribit-app-api/websocket/user/userchangeskindcurrencyinterval) | Order and position changes by kind and currency |
> | [user.combo_trades.{instrument_name}.{interval}](https://docs.cdp.coinbase.com/api-reference/coinbase-deribit-app-api/websocket/user/usercombo_tradesinstrument_nameinterval) | Combo trades, one instrument |
> | [user.combo_trades.{kind}.{currency}.{interval}](https://docs.cdp.coinbase.com/api-reference/coinbase-deribit-app-api/websocket/user/usercombo_tradeskindcurrencyinterval) | Combo trades by kind and currency |
> | [user.isolated.changes.{instrument_name}.{interval}](https://docs.cdp.coinbase.com/api-reference/coinbase-deribit-app-api/websocket/user/userisolatedchangesinstrument_nameinterval) | Isolated-subaccount changes, one instrument |
> | [user.isolated.changes.{kind}.{currency}.{interval}](https://docs.cdp.coinbase.com/api-reference/coinbase-deribit-app-api/websocket/user/userisolatedchangeskindcurrencyinterval) | Isolated-subaccount changes by kind and currency |
> | [user.isolated.liquidation](https://docs.cdp.coinbase.com/api-reference/coinbase-deribit-app-api/websocket/user/userisolatedliquidation) | Isolated-subaccount liquidation events |
> | [user.isolated.orders.{instrument_name}.{interval}](https://docs.cdp.coinbase.com/api-reference/coinbase-deribit-app-api/websocket/user/userisolatedordersinstrument_nameinterval) | Isolated-subaccount orders, one instrument |

## Advanced Trade WebSocket Endpoints (continued 5)

> | [user.isolated.orders.{kind}.{currency}.{interval}](https://docs.cdp.coinbase.com/api-reference/coinbase-deribit-app-api/websocket/user/userisolatedorderskindcurrencyinterval) | Isolated-subaccount orders by kind and currency |
> | [user.isolated.portfolio.{currency}](https://docs.cdp.coinbase.com/api-reference/coinbase-deribit-app-api/websocket/user/userisolatedportfoliocurrency) | Isolated-subaccount portfolio and balances |
> | [user.isolated.trades.{instrument_name}.{interval}](https://docs.cdp.coinbase.com/api-reference/coinbase-deribit-app-api/websocket/user/userisolatedtradesinstrument_nameinterval) | Isolated-subaccount fills, one instrument |
> | [user.isolated.trades.{kind}.{currency}.{interval}](https://docs.cdp.coinbase.com/api-reference/coinbase-deribit-app-api/websocket/user/userisolatedtradeskindcurrencyinterval) | Isolated-subaccount fills by kind and currency |
> | [user.lock](https://docs.cdp.coinbase.com/api-reference/coinbase-deribit-app-api/websocket/user/userlock) | Account lock and unlock events |
> | [user.orders.{instrument_name}.{interval}](https://docs.cdp.coinbase.com/api-reference/coinbase-deribit-app-api/websocket/user/userordersinstrument_nameinterval) | Your orders, one instrument |
> | [user.orders.{instrument_name}.raw](https://docs.cdp.coinbase.com/api-reference/coinbase-deribit-app-api/websocket/user/userordersinstrument_nameraw) | Your orders, one instrument, every update |
> | [user.orders.{kind}.{currency}.{interval}](https://docs.cdp.coinbase.com/api-reference/coinbase-deribit-app-api/websocket/user/userorderskindcurrencyinterval) | Your orders by kind and currency |
> | [user.orders.{kind}.{currency}.raw](https://docs.cdp.coinbase.com/api-reference/coinbase-deribit-app-api/websocket/user/userorderskindcurrencyraw) | Your orders by kind and currency, every update |
