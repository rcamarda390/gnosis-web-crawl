---
title: "Isolated Positions API Guide: 2.10 Read positions, open orders, and history"
category: general
audience: agent
tags: ["coinbase-advanced-trade"]
source_url: https://docs.cdp.coinbase.com/coinbase-app/advanced-trade-apis/guides/derivatives/isolated-positions
last_reviewed: 2026-11-25
verified_against: "docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25"
task: "Use Isolated Positions API Guide: 2.10 Read positions, open orders, and history."
relates_to:
  - by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-guides-derivatives-isolated-positions.md
  - by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-guides-derivatives-isolated-positions-6.md
  - by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-guides-derivatives-isolated-positions-8.md
---

# Isolated Positions API Guide

> Source: https://docs.cdp.coinbase.com/coinbase-app/advanced-trade-apis/guides/derivatives/isolated-positions · Verified against: docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Isolated Positions API Guide: 2.10 Read positions, open orders, and history.

## 2.10 Read positions, open orders, and history

Main-account aggregates:
```json theme={null}
{
"jsonrpc": "2.0",
"id": 13,
"method": "private/get_positions",
"params": {
"currency": "any",
"include_isolated": true
}
}
```
```json theme={null}
{
"jsonrpc": "2.0",
"id": 13,
"result": [
{
"instrument_name": "SOL_USDC-PERPETUAL",
"user_id": 123456,
"main_uid": 1000,
"isolated": true,
"direction": "buy",
"size": 1000.0,
"size_currency": 10.0
}
]
}
```
[private/get_position](https://docs.cdp.coinbase.com/api-reference/account-management/private-get_position) (singular) with an instrument name and include_isolated: true resolves a position by instrument. When a bound isolated slot exists for the instrument, the singular call returns the isolated position and does not show a coexisting cross position; omit include_isolated: true to read the cross position, or use plural get_positions with include_isolated: true to retrieve both.
```json theme={null}
{
"jsonrpc": "2.0",
"id": 14,
"method": "private/get_open_orders",
"params": {
"include_isolated": true
}
}
```
```json theme={null}
{
"jsonrpc": "2.0",
"id": 14,
"result": [
{
"order_id": "",
"instrument_name": "SOL_USDC-PERPETUAL",
"user_id": 123456,
"main_uid": 1000,
"isolated": true,
"order_state": "open"
}
]
}
```
Direct reads target one slot by subaccount_id:
```json theme={null}
{
"jsonrpc": "2.0",
"id": 15,
"method": "private/get_positions",
"params": {
"currency": "any",
"subaccount_id": 123456
}
}
```
```json theme={null}
{
"jsonrpc": "2.0",
"id": 16,
"method": "private/get_open_orders",
"params": {
"subaccount_id": 123456
}
}
```
Direct targeting requires authority over the subaccount; main-account
credentials have it for their own slots. If rejected, use the aggregates
instead.
History is account-specific. Query order, trade, settlement, and transaction history for each isolated slot with subaccount_id. A recycled slot can contain records for multiple instruments, so key your records by subaccount_id and instrument_name.

## 2.10 Read positions, open orders, and history (cont. 1)

Settlements and transaction logs are also slot-scoped:
To query isolated perpetual settlements, call [private/get_settlement_history_by_currency](https://docs.cdp.coinbase.com/api-reference/trading/private-get_settlement_history_by_currency)
with subaccount_id:
```json theme={null}
{
"jsonrpc": "2.0",
"id": 21,
"method": "private/get_settlement_history_by_currency",
"params": {
"currency": "USDC",
"subaccount_id": 123456,
"count": 100
}
}
```
Isolated perpetual settlements are recorded per slot (including funding fees when
non-zero) and are ONLY visible when targeting the slot via subaccount_id.
Passing include_isolated: true to get_settlement_history_by_currency has no
effect on settlement history queries.
To audit full ledger movements for a slot, call [private/get_transaction_log](https://docs.cdp.coinbase.com/api-reference/account-management/private-get_transaction_log)
with subaccount_id, start_timestamp, and end_timestamp (start_timestamp and end_timestamp are mandatory; omitting either returns -32602 value required):
```json theme={null}
{
"jsonrpc": "2.0",
"id": 22,
"method": "private/get_transaction_log",
"params": {
"currency": "USDC",
"subaccount_id": 123456,
"start_timestamp": 1787109600000,
"end_timestamp": 1787196000000,
"count": 100
}
}
```
When an isolated position closes, the API may create transaction-log entries for both the isolated subaccount and the main account. Do not rely on a specific transaction type or on values inside info, because they can vary. Use the top-level cashflow field to review money movements. The role field is only available for some transfer types. Treat a cleared isolated_margin_instrument value as the confirmation that the isolated slot was recycled.
