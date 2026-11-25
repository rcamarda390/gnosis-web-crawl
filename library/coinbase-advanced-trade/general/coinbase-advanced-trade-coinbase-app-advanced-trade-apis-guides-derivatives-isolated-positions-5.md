---
title: "Isolated Positions API Guide: 2.4 Place an isolated order"
category: general
audience: agent
tags: ["coinbase-advanced-trade"]
source_url: https://docs.cdp.coinbase.com/coinbase-app/advanced-trade-apis/guides/derivatives/isolated-positions
last_reviewed: 2026-11-25
verified_against: "docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25"
task: "Use Isolated Positions API Guide: 2.4 Place an isolated order."
relates_to:
  - by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-guides-derivatives-isolated-positions.md
  - by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-guides-derivatives-isolated-positions-4.md
  - by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-guides-derivatives-isolated-positions-6.md
---

# Isolated Positions API Guide

> Source: https://docs.cdp.coinbase.com/coinbase-app/advanced-trade-apis/guides/derivatives/isolated-positions · Verified against: docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Isolated Positions API Guide: 2.4 Place an isolated order.

## 2.4 Place an isolated order

Before placing an isolated order, use [private/get_margins](https://docs.cdp.coinbase.com/api-reference/trading/private-get_margins) with isolated: true to preview the margin requirement in isolated scope.
```json theme={null}
{
"jsonrpc": "2.0",
"id": 5,
"method": "private/buy",
"params": {
"instrument_name": "SOL_USDC-PERPETUAL",
"amount": 10,
"type": "limit",
"price": 100,
"isolated": true
}
}
```
```json theme={null}
{
"jsonrpc": "2.0",
"id": 5,
"result": {
"order": {
"order_id": "",
"instrument_name": "SOL_USDC-PERPETUAL",
"user_id": 123456,
"main_uid": 1000,
"isolated": true,
"order_state": "",
"filled_amount": 0
},
"trades": []
}
}
```
The response identifies the provisioned slot through order.user_id.

## 2.5 Manage collateral

Collateral moves between the main account and the slot in three ways.
Automatic allocation: on a risk-increasing order with allocated_margin
omitted, the API calculates the required amount. If you supply it, the amount
must meet the required minimum, or the order fails with `14033
isolated_allocated_too_low; the error data returns required_minimum` and
suggested_amount (see 3.3).
Manual top-up with [private/submit_transfer_between_subaccounts](https://docs.cdp.coinbase.com/api-reference/wallet/private-submit_transfer_between_subaccounts):
```json theme={null}
{
"jsonrpc": "2.0",
"id": 6,
"method": "private/submit_transfer_between_subaccounts",
"params": {
"currency": "USDC",
"amount": 50,
"source": 1000,
"destination": 123456
}
}
```
source is the main account ID and destination the slot ID. Common failures:
10009 not_enough_funds (insufficient balance or wrong currency) and
12100 transfer_not_allowed (invalid or unauthorized destination subaccount ID).
Confirm completion through the portfolio channel or a fresh account summary, not
the transfer response alone.
On a risk-reducing order, a supplied allocated_margin is transferred as-is.
Omit it on closes unless you mean to add collateral.
Collateral returns to the main account automatically when the slot is
recycled; there is no separate withdrawal step.

## 2.6 Set leverage

Both [private/get_leverage](https://docs.cdp.coinbase.com/api-reference/account-management/private-get_leverage) and [private/set_leverage](https://docs.cdp.coinbase.com/api-reference/trading/private-set_leverage) take isolated: true to
target the isolated slot scope. Omitting isolated: true on [private/get_leverage](https://docs.cdp.coinbase.com/api-reference/account-management/private-get_leverage)
or [private/set_leverage](https://docs.cdp.coinbase.com/api-reference/trading/private-set_leverage) silently acts on cross leverage instead of returning an
error. Direct targeting via subaccount_id is not a substitute for the flag on
leverage calls and is rejected with 14020 only_for_retail_brokers.
Isolated leverage can be configured before a slot is active or bound.
```json theme={null}
{
"jsonrpc": "2.0",
"id": 7,
"method": "private/get_leverage",
"params": {
"instrument_name": "SOL_USDC-PERPETUAL",
"isolated": true
}
}
```
```json theme={null}
{
"jsonrpc": "2.0",
"id": 7,
"method": "private/set_leverage",
"params": {
"instrument_name": "SOL_USDC-PERPETUAL",
"leverage": 5,
"isolated": true
}
}
```

## 2.7 Edit an isolated order

Send [private/edit](https://docs.cdp.coinbase.com/api-reference/trading/private-edit) or [private/edit_by_label](https://docs.cdp.coinbase.com/api-reference/trading/private-edit_by_label) from the main account with
isolated: true:
```json theme={null}
{
"jsonrpc": "2.0",
"id": 8,
"method": "private/edit",
"params": {
"order_id": "",
"amount": 12,
"price": 99,
"isolated": true
}
}
```
An edit that increases risk can include allocated_margin to top up the slot
in the same call. Editing by targeting the slot directly with subaccount_id is
rejected with 14020 only_for_retail_brokers; always edit from the main account
with isolated: true.
