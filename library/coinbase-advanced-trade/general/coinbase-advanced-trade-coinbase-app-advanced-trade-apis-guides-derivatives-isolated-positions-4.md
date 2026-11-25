---
title: "Isolated Positions API Guide: 2.1 Authenticate and subscribe (cont. 1)"
category: general
audience: agent
tags: ["coinbase-advanced-trade"]
source_url: https://docs.cdp.coinbase.com/coinbase-app/advanced-trade-apis/guides/derivatives/isolated-positions
last_reviewed: 2026-11-25
verified_against: "docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25"
task: "Use Isolated Positions API Guide: 2.1 Authenticate and subscribe (cont. 1)."
relates_to:
  - by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-guides-derivatives-isolated-positions.md
  - by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-guides-derivatives-isolated-positions-3.md
  - by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-guides-derivatives-isolated-positions-5.md
---

# Isolated Positions API Guide

> Source: https://docs.cdp.coinbase.com/coinbase-app/advanced-trade-apis/guides/derivatives/isolated-positions · Verified against: docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Isolated Positions API Guide: 2.1 Authenticate and subscribe (cont. 1).

## 2.1 Authenticate and subscribe (cont. 1)

\* For orders, trades, and changes: user.isolated...., where  is future or any,  is a currency code or any, and  is raw, 100ms, or agg2. An instrument name can replace ., for example user.isolated.orders.SOL_USDC-PERPETUAL.raw`.
\* For portfolio: user.isolated.portfolio., where  is a currency code or any (e.g. USDC or user.isolated.portfolio.any`).
\* For liquidation: user.isolated.liquidation.
Compare the result array against the channels you requested: unsupported
channels are silently omitted. Base channels (user.orders.\*, user.trades.\*,
user.changes.\*) carry main-account activity only; subscribe to both sets if
you track cross and isolated activity.
Events carry the owning slot's user_id, plus main_uid and isolated: true
on order, trade, and change records. When a slot is recycled, the portfolio
channel emits a final frame with zeroed equity and margin fields. A
liquidation notification reports an event, not slot readiness; refresh
positions, orders, portfolio state, and the binding afterward.

## 2.2 Discover isolated subaccounts

Call [private/get_subaccounts](https://docs.cdp.coinbase.com/api-reference/account-management/private-get_subaccounts) with include_isolated: true on application startup
or reconnection to discover existing active slots and their assigned subaccount_ids.
> [!NOTE]
>
> If you have not placed an isolated order yet, [private/get_subaccounts](https://docs.cdp.coinbase.com/api-reference/account-management/private-get_subaccounts) returns \*\*only your main account\*\*. Isolated subaccounts are lazily provisioned when you submit your first order with isolated: true (see Place an isolated order).
```json theme={null}
{
"jsonrpc": "2.0",
"id": 2,
"method": "private/get_subaccounts",
"params": {
"include_isolated": true
}
}
```
```json theme={null}
{
"jsonrpc": "2.0",
"id": 2,
"result": [
{
"id": 1000,
"type": "main",
"isolated": null,
"isolated_margin_instrument": null
},
{
"id": 123456,
"type": "subaccount",
"isolated": true,
"isolated_margin_instrument": "SOL_USDC-PERPETUAL"
}
]
}
```
id is the value to pass as subaccount_id on direct reads and history
queries. isolated: true distinguishes a managed slot from a regular
subaccount. isolated_margin_instrument is the reported binding. It becomes
null after recycling and may later name another instrument.
For per-slot positions and open orders in one call, use
[private/get_subaccounts_details](https://docs.cdp.coinbase.com/api-reference/account-management/private-get_subaccounts_details):
```json theme={null}
{
"jsonrpc": "2.0",
"id": 3,
"method": "private/get_subaccounts_details",
"params": {
"currency": "USDC",
"include_isolated": true,
"with_open_orders": true
}
}
```

## 2.3 Monitor risk

```json theme={null}
{
"jsonrpc": "2.0",
"id": 4,
"method": "private/get_account_summaries",
"params": {
"extended": true,
"include_isolated": true
}
}
```
The plural [private/get_account_summaries](https://docs.cdp.coinbase.com/api-reference/account-management/private-get_account_summaries) endpoint does not parse a currency
parameter; summaries for all portfolio currencies are always returned for both main
and isolated subaccounts. With include_isolated: true, it returns active
isolated subaccounts under isolated_account_summaries as a list of entries
with the structure { "id": 123456, "summaries": [ ... ] }. The risk fields
(equity, margin_balance, initial_margin, maintenance_margin,
available_funds) live on the per-currency rows inside the nested summaries
array, not flat on the slot entry.
Callers must select the matching currency row (e.g. USDC) from summaries
client-side. Only active/bound slots appear in isolated_account_summaries
(recycled slots are omitted). Fields are numeric (zero where applicable); nulls
are anomalous. If a slot's aggregation fails, the slot is omitted entirely.
Evaluate risk per isolated slot, not against the cross account. Call [private/get_account_summary](https://docs.cdp.coinbase.com/api-reference/account-management/private-get_account_summary) with subaccount_id for a direct, per-slot check.
