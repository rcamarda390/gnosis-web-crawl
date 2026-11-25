---
title: "Isolated Positions API Guide: 1.3 Slots are recycled and IDs are reused"
category: general
audience: agent
tags: ["coinbase-advanced-trade"]
source_url: https://docs.cdp.coinbase.com/coinbase-app/advanced-trade-apis/guides/derivatives/isolated-positions
last_reviewed: 2026-11-25
verified_against: "docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25"
task: "Use Isolated Positions API Guide: 1.3 Slots are recycled and IDs are reused."
relates_to:
  - by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-guides-derivatives-isolated-positions.md
  - by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-guides-derivatives-isolated-positions-2.md
  - by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-guides-derivatives-isolated-positions-4.md
---

# Isolated Positions API Guide

> Source: https://docs.cdp.coinbase.com/coinbase-app/advanced-trade-apis/guides/derivatives/isolated-positions · Verified against: docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Isolated Positions API Guide: 1.3 Slots are recycled and IDs are reused.

## 1.3 Slots are recycled and IDs are reused

A slot binds to one instrument at a time, reported as
isolated_margin_instrument. A slot is recycled only when both conditions
hold:
\* no position has a non-zero size;
\* no open order remains.
On recycling, remaining collateral settles back to the main account and the
binding clears. The subaccount ID itself is retained and can later be bound to
a different instrument. Two consequences:
\* History for one subaccount_id can span multiple instruments. Key audit
trails by subaccount_id, instrument_name, and timestamp.
\* Do not cache an instrument-to-subaccount mapping. Rediscover it.

## 1.4 Orders auto-allocate margin and slots auto-sweep on close

Placing a risk-increasing order with isolated: true automatically transfers the
required margin from the main account to the slot, unless you supply allocated_margin
explicitly. If passed, allocated_margin must meet the required minimum, or placement
fails with 14033 isolated_allocated_too_low.
When an isolated position is completely closed and has no open orders, an \*\*auto-sweep\*\*
automatically transfers all remaining collateral and P\&L back to the main account and
recycles the slot. Partial position reductions or leverage increases do not trigger a
partial auto-sweep; excess margin remains in the slot until complete closure or [manual transfer](https://docs.cdp.coinbase.com/api-reference/wallet/private-submit_transfer_between_subaccounts.md).

## 2.1 Authenticate and subscribe

Authenticate HTTP and WebSocket sessions as the main account before you call private methods or subscribe. For the authentication flow, see the [Global Derivatives technical guide](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-guides-derivatives-technical.md).
Subscribe to the [isolated order](https://docs.cdp.coinbase.com/api-reference/coinbase-deribit-app-api/websocket/user/userisolatedorderskindcurrencyinterval.md), [isolated trade](https://docs.cdp.coinbase.com/api-reference/coinbase-deribit-app-api/websocket/user/userisolatedtradeskindcurrencyinterval.md), [isolated change](https://docs.cdp.coinbase.com/api-reference/coinbase-deribit-app-api/websocket/user/userisolatedchangeskindcurrencyinterval.md), [isolated portfolio](https://docs.cdp.coinbase.com/api-reference/coinbase-deribit-app-api/websocket/user/userisolatedportfoliocurrency.md), and [isolated liquidation](https://docs.cdp.coinbase.com/api-reference/coinbase-deribit-app-api/websocket/user/userisolatedliquidation.md) channels. For all private channels and the AsyncAPI specification, see [Global Derivatives WebSocket endpoints](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-websocket-websocket-endpoints.md):
```json theme={null}
{
"jsonrpc": "2.0",
"id": 1,
"method": "private/subscribe",
"params": {
"channels": [
"user.isolated.orders.any.USDC.100ms",
"user.isolated.trades.any.USDC.100ms",
"user.isolated.changes.any.USDC.100ms",
"user.isolated.portfolio.USDC",
"user.isolated.liquidation"
]
}
}
```
```json theme={null}
{
"jsonrpc": "2.0",
"id": 1,
"result": [
"user.isolated.orders.any.USDC.100ms",
"user.isolated.trades.any.USDC.100ms",
"user.isolated.changes.any.USDC.100ms",
"user.isolated.portfolio.USDC",
"user.isolated.liquidation"
]
}
```
Channel grammar depends on the channel family:
