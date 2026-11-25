---
title: "Technical Migration Guide: Auth example"
category: general
audience: agent
tags: ["coinbase-advanced-trade"]
source_url: https://docs.cdp.coinbase.com/coinbase-app/advanced-trade-apis/guides/derivatives/technical
last_reviewed: 2026-11-25
verified_against: "docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25"
task: "Use Technical Migration Guide: Auth example."
relates_to:
  - by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-guides-derivatives-technical.md
  - by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-guides-derivatives-technical-3.md
---

# Technical Migration Guide

> Source: https://docs.cdp.coinbase.com/coinbase-app/advanced-trade-apis/guides/derivatives/technical · Verified against: docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Technical Migration Guide: Auth example.

## Auth example

Exchange your CDP key for an access token, then trade:
```json theme={null}
// public/auth — exchange your CDP key for an access token
{
"jsonrpc": "2.0",
"id": 1,
"method": "public/auth",
"params": { "grant_type": "coinbase_cdp", "token": "" }
}
// To trade, send the returned access token in the Authorization: Bearer  header
// (for websockets the channel is authenticated, see below)
{
"jsonrpc": "2.0",
"id": 2,
"method": "private/buy",
"params": {
"instrument_name": "BTC_USDC-PERPETUAL",
"amount": 0.001,
"type": "limit",
"price": 65000.5
}
}
```
> [tab] HTTP
>
> CDP key authentication over HTTP
>
> \* You create a JWT, no round-trip to Coinbase. See [creating a JWT](https://docs.cdp.coinbase.com/coinbase-app/authentication-authorization/api-key-authentication.md#generating-a-jwt).
> \* It lasts only \~120s, use a fresh JWT for every public/auth call.
> \* You need to provide the Deribit access token on each private method call.
> \* Refresh the Deribit access token every 15 minutes.
> [tab] WebSocket
>
> CDP key authentication over WebSocket
>
> \* You create a JWT, no round-trip to Coinbase. See [creating a JWT](https://docs.cdp.coinbase.com/coinbase-app/authentication-authorization/api-key-authentication.md#generating-a-jwt).
> \* It lasts only \~120s, use a fresh JWT for every public/auth call.
> \* When you call public/auth that authorizes the websocket session, no return token is needed to access private methods.
> \* Refresh the websockets authentication before it expires (\~50 minutes).
> [!NOTE]
>
> \*\*Tip\*\*: Send public/auth as a POST with the credential in the request body, so it stays out of URLs, browser history, and access logs. The example below shows the calls.

## Attaching a Take Profit / Stop Loss (OTOCO)

The combined take-profit / stop-loss order is replaced by an entry order with two attached exit legs. Set linked_order_type to one_triggers_one_cancels_other and supply the legs in otoco_config.
When the entry fills it places both exits; whichever fills first cancels the other. Each leg returns its own order ID.
```json theme={null}
{
"jsonrpc": "2.0",
"id": 1,
"method": "private/buy",
"params": {
"instrument_name": "BTC_USDC-PERPETUAL",
"amount": 0.1,
"type": "limit",
"price": 60000,
"linked_order_type": "one_triggers_one_cancels_other",
"otoco_config": [
{ "type": "take_limit", "direction": "sell", "amount": 0.1, "price": 65000, "trigger": "last_price" },
{ "type": "stop_market", "direction": "sell", "amount": 0.1, "trigger_price": 55000, "trigger": "mark_price" }
]
}
}
```
