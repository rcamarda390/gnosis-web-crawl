---
title: "Advanced Trade WebSocket Endpoints: Advanced Trade WebSocket Endpoints (continued 6)"
category: general
audience: agent
tags: ["coinbase-advanced-trade"]
source_url: https://docs.cdp.coinbase.com/coinbase-app/advanced-trade-apis/websocket/websocket-endpoints
last_reviewed: 2026-11-25
verified_against: "docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25"
task: "Use Advanced Trade WebSocket Endpoints: Advanced Trade WebSocket Endpoints (continued 6)."
relates_to:
  - by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-websocket-websocket-endpoints.md
  - by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-websocket-websocket-endpoints-3.md
---

# Advanced Trade WebSocket Endpoints

> Source: https://docs.cdp.coinbase.com/coinbase-app/advanced-trade-apis/websocket/websocket-endpoints · Verified against: docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Advanced Trade WebSocket Endpoints: Advanced Trade WebSocket Endpoints (continued 6).

## Advanced Trade WebSocket Endpoints (continued 6)

> | [user.portfolio.{currency}](https://docs.cdp.coinbase.com/api-reference/coinbase-deribit-app-api/websocket/user/userportfoliocurrency) | Portfolio and balances |
> | [user.position_lock](https://docs.cdp.coinbase.com/api-reference/coinbase-deribit-app-api/websocket/user/userposition_lock) | Position lock state changes |
> | [user.trades.{instrument_name}.{interval}](https://docs.cdp.coinbase.com/api-reference/coinbase-deribit-app-api/websocket/user/usertradesinstrument_nameinterval) | Your fills, one instrument |
> | [user.trades.{kind}.{currency}.{interval}](https://docs.cdp.coinbase.com/api-reference/coinbase-deribit-app-api/websocket/user/usertradeskindcurrencyinterval) | Your fills by kind and currency |
> | [user.trailing_orders.trigger_price.{currency}](https://docs.cdp.coinbase.com/api-reference/coinbase-deribit-app-api/websocket/user/usertrailing_orderstrigger_pricecurrency) | Trailing order trigger-price updates |
>
> #### Notes
>
> \* This is a different host from the public WebSocket.
> \* HTTP methods from REST Endpoints run on this connection only. They are not available on the public streams host.
> \* Subscribe with private/subscribe after public/auth.
> \* A .raw interval needs a private connection, so those channels stay on the private host.
> \* A public public/subscribe on this host is rejected (-32601).
