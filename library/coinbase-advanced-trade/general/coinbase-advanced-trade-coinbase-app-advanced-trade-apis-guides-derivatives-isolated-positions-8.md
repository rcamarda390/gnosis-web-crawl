---
title: "Isolated Positions API Guide: 3.1 Production startup sequence"
category: general
audience: agent
tags: ["coinbase-advanced-trade"]
source_url: https://docs.cdp.coinbase.com/coinbase-app/advanced-trade-apis/guides/derivatives/isolated-positions
last_reviewed: 2026-11-25
verified_against: "docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25"
task: "Use Isolated Positions API Guide: 3.1 Production startup sequence."
relates_to:
  - by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-guides-derivatives-isolated-positions.md
  - by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-guides-derivatives-isolated-positions-7.md
  - by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-guides-derivatives-isolated-positions-9.md
---

# Isolated Positions API Guide

> Source: https://docs.cdp.coinbase.com/coinbase-app/advanced-trade-apis/guides/derivatives/isolated-positions · Verified against: docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Isolated Positions API Guide: 3.1 Production startup sequence.

## 3.1 Production startup sequence

Initialize in this order so you never trade on a partial view:
1. Authenticate the HTTP and WebSocket sessions as the main account.
2. Subscribe to the user.isolated.\* channels and verify the accepted list.
3. Snapshot with [private/get_subaccounts](https://docs.cdp.coinbase.com/api-reference/account-management/private-get_subaccounts) (include_isolated: true),
[private/get_positions](https://docs.cdp.coinbase.com/api-reference/account-management/private-get_positions) (include_isolated: true),
[private/get_open_orders](https://docs.cdp.coinbase.com/api-reference/trading/private-get_open_orders) (include_isolated: true), and
[private/get_account_summaries](https://docs.cdp.coinbase.com/api-reference/account-management/private-get_account_summaries) (include_isolated: true).
4. Reconcile positions and orders against slot IDs into local state.
5. Enable order placement.

## 3.2 Cleanup checklist

1. Fetch [private/get_subaccounts](https://docs.cdp.coinbase.com/api-reference/account-management/private-get_subaccounts) with include_isolated: true and record each active slot's binding.
2. Cancel the slot's resting orders with include_isolated: true on mass cancels or isolated: true on single cancels.
3. Close the remaining position with [private/close_position](https://docs.cdp.coinbase.com/api-reference/trading/private-close_position) and isolated: true, or with a manual reduce-only order.
4. Confirm that the slot has no open orders or position. If it is missing from an aggregate, query it directly with subaccount_id.
5. Refresh subaccounts until isolated_margin_instrument clears and funds settle to the main account.
6. For audit evidence, key slot history by subaccount_id and instrument_name.

## 3.3 Error reference

Errors arrive in the JSON-RPC error object; some isolated validation errors
include a data object with machine-readable fields:
```json theme={null}
{
"jsonrpc": "2.0",
"id": 1,
"error": {
"code": 14033,
"message": "isolated_allocated_too_low",
"data": {
"allocated_margin": 5,
"required_minimum": 9.9,
"suggested_amount": 10,
"required_im_delta": 10.5
}
}
}
```
| Error or symptom | Cause and action |
| - | - |
| 12001 too_many_subaccounts | The main account reached its configured total open-subaccount limit (20 by default) and no recyclable slot was available. Clear existing isolated risk and orders, or have the account limit reviewed. |
| 14033 isolated_allocated_too_low | A supplied allocated_margin on a risk-increasing order was below the required minimum. Omit it for automatic calculation, or use required_minimum / suggested_amount from the error data. |
| 14034 insufficient_cleared_balance | The main account lacks cleared balance to fund the allocation. Reduce size or allocated_margin, or free up main-account balance. |
| 14020 only_for_retail_brokers | An edit was sent targeting the slot directly via subaccount_id. Edit from the main account with isolated: true. |
| order_not_found or not_owner_of_order on cancel or edit | The order belongs to a slot and the request searched the main account. Confirm the order ID, then retry with isolated: true. |
| Isolated orders survive a bulk cancel | Mass-cancel methods skip isolated slots unless include_isolated: true is sent. |
| Hidden data is absent from a list or snapshot | Send include_isolated: true. isolated is a record attribute, not a visibility switch. |
| A bound slot is missing from an aggregate read | Aggregates are best-effort. Query the slot directly with subaccount_id. |

## 3.3 Error reference (cont. 1)

| Transfer fails with 10009 not_enough_funds or 12100 transfer_not_allowed | Check available funds, currency, or destination subaccount authorization. 10009 indicates insufficient funds or invalid currency; 12100 indicates an unauthorized destination. |
| History looks mixed across instruments | The slot ID was recycled and reused. Key records by subaccount_id and instrument_name. |
