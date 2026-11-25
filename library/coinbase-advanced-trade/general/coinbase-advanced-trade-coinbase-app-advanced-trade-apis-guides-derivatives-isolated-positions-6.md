---
title: "Isolated Positions API Guide: 2.8 Cancel isolated orders"
category: general
audience: agent
tags: ["coinbase-advanced-trade"]
source_url: https://docs.cdp.coinbase.com/coinbase-app/advanced-trade-apis/guides/derivatives/isolated-positions
last_reviewed: 2026-11-25
verified_against: "docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25"
task: "Use Isolated Positions API Guide: 2.8 Cancel isolated orders."
relates_to:
  - by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-guides-derivatives-isolated-positions.md
  - by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-guides-derivatives-isolated-positions-5.md
  - by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-guides-derivatives-isolated-positions-7.md
---

# Isolated Positions API Guide

> Source: https://docs.cdp.coinbase.com/coinbase-app/advanced-trade-apis/guides/derivatives/isolated-positions · Verified against: docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Isolated Positions API Guide: 2.8 Cancel isolated orders.

## 2.8 Cancel isolated orders

Single order:
```json theme={null}
{
"jsonrpc": "2.0",
"id": 9,
"method": "private/cancel",
"params": {
"order_id": "",
"isolated": true
}
}
```
Without isolated: true, the cancel searches only the main account and
returns order_not_found or not_owner_of_order. Treat either code as "the
flag was missing or the ID is wrong", not as proof the order no longer exists.
Mass cancel:
```json theme={null}
{
"jsonrpc": "2.0",
"id": 10,
"method": "private/cancel_all_by_instrument",
"params": {
"instrument_name": "SOL_USDC-PERPETUAL",
"include_isolated": true
}
}
```
[private/cancel_all](https://docs.cdp.coinbase.com/api-reference/trading/private-cancel_all), [private/cancel_all_by_currency](https://docs.cdp.coinbase.com/api-reference/trading/private-cancel_all_by_currency), and [private/cancel_by_label](https://docs.cdp.coinbase.com/api-reference/trading/private-cancel_by_label) take the same flag. With include_isolated: true, a mass-cancel method includes matching open orders from the main account and every active isolated-margin subaccount. [private/cancel_all](https://docs.cdp.coinbase.com/api-reference/trading/private-cancel_all) therefore cancels all open cross-margin and isolated-margin orders; filtered mass-cancel methods apply their instrument, currency, or label filter across both scopes.

## 2.9 Close, reduce, or reverse a position

The simplest close is [private/close_position](https://docs.cdp.coinbase.com/api-reference/trading/private-close_position) with isolated: true. The API
resolves the slot, reads the current position, and submits an opposite-side
reduce-only order for the full size:
```json theme={null}
{
"jsonrpc": "2.0",
"id": 11,
"method": "private/close_position",
"params": {
"instrument_name": "SOL_USDC-PERPETUAL",
"type": "market",
"isolated": true
}
}
```
For manual control, submit an opposite-side reduce-only order with isolated: true:
```json theme={null}
{
"jsonrpc": "2.0",
"id": 12,
"method": "private/sell",
"params": {
"instrument_name": "SOL_USDC-PERPETUAL",
"amount": 10,
"type": "market",
"reduce_only": true,
"isolated": true
}
}
```
An isolated slot is recycled only after its position is closed and all open orders are cancelled. If a close order remains unfilled, cancel or replace it as needed, then confirm that the position and open orders are cleared before relying on the collateral auto-sweep.
