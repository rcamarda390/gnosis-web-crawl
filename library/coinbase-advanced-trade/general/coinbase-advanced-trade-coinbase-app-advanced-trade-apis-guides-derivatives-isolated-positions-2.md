---
title: "Isolated Positions API Guide: 1.2 Two flags: routing versus visibility (cont. 1)"
category: general
audience: agent
tags: ["coinbase-advanced-trade"]
source_url: https://docs.cdp.coinbase.com/coinbase-app/advanced-trade-apis/guides/derivatives/isolated-positions
last_reviewed: 2026-11-25
verified_against: "docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25"
task: "Use Isolated Positions API Guide: 1.2 Two flags: routing versus visibility (cont. 1)."
relates_to:
  - by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-guides-derivatives-isolated-positions.md
  - by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-guides-derivatives-isolated-positions-3.md
---

# Isolated Positions API Guide

> Source: https://docs.cdp.coinbase.com/coinbase-app/advanced-trade-apis/guides/derivatives/isolated-positions · Verified against: docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Isolated Positions API Guide: 1.2 Two flags: routing versus visibility (cont. 1).

## 1.2 Two flags: routing versus visibility (cont. 1)

| Single-order operations | [private/buy](https://docs.cdp.coinbase.com/api-reference/trading/private-buy), [private/sell](https://docs.cdp.coinbase.com/api-reference/trading/private-sell), [private/edit](https://docs.cdp.coinbase.com/api-reference/trading/private-edit), [private/edit_by_label](https://docs.cdp.coinbase.com/api-reference/trading/private-edit_by_label), [private/cancel](https://docs.cdp.coinbase.com/api-reference/trading/private-cancel), [private/close_position](https://docs.cdp.coinbase.com/api-reference/trading/private-close_position), [private/get_margins](https://docs.cdp.coinbase.com/api-reference/trading/private-get_margins), [private/get_leverage](https://docs.cdp.coinbase.com/api-reference/account-management/private-get_leverage), [private/set_leverage](https://docs.cdp.coinbase.com/api-reference/trading/private-set_leverage), [private/get_order_state](https://docs.cdp.coinbase.com/api-reference/trading/private-get_order_state), [private/get_user_trades_by_order](https://docs.cdp.coinbase.com/api-reference/trading/private-get_user_trades_by_order), [private/get_max_order_size](https://docs.cdp.coinbase.com/api-reference/trading/private-get_max_order_size), [private/get_order_margin_by_ids](https://docs.cdp.coinbase.com/api-reference/trading/private-get_order_margin_by_ids) | isolated: true | Acts on cross margin. [private/cancel](https://docs.cdp.coinbase.com/api-reference/trading/private-cancel) and [private/edit](https://docs.cdp.coinbase.com/api-reference/trading/private-edit) return order_not_found or not_owner_of_order. |

## 1.2 Two flags: routing versus visibility (cont. 2)

| Main-account aggregates | [private/get_subaccounts](https://docs.cdp.coinbase.com/api-reference/account-management/private-get_subaccounts), [private/get_subaccounts_details](https://docs.cdp.coinbase.com/api-reference/account-management/private-get_subaccounts_details), [private/get_positions](https://docs.cdp.coinbase.com/api-reference/account-management/private-get_positions), [private/get_position](https://docs.cdp.coinbase.com/api-reference/account-management/private-get_position), [private/get_open_orders](https://docs.cdp.coinbase.com/api-reference/trading/private-get_open_orders), [private/get_account_summaries](https://docs.cdp.coinbase.com/api-reference/account-management/private-get_account_summaries), [private/get_order_state_by_label](https://docs.cdp.coinbase.com/api-reference/trading/private-get_order_state_by_label) | include_isolated: true | Excludes hidden isolated slots. |
| Mass cancel | [private/cancel_all](https://docs.cdp.coinbase.com/api-reference/trading/private-cancel_all), [private/cancel_all_by_instrument](https://docs.cdp.coinbase.com/api-reference/trading/private-cancel_all_by_instrument), [private/cancel_all_by_currency](https://docs.cdp.coinbase.com/api-reference/trading/private-cancel_all_by_currency), [private/cancel_by_label](https://docs.cdp.coinbase.com/api-reference/trading/private-cancel_by_label) | include_isolated: true | Cancels main-account orders only; isolated orders stay open. |

## 1.2 Two flags: routing versus visibility (cont. 3)

| History | [private/get_order_history_by_currency](https://docs.cdp.coinbase.com/api-reference/trading/private-get_order_history_by_currency), [private/get_user_trades_by_currency](https://docs.cdp.coinbase.com/api-reference/trading/private-get_user_trades_by_currency), [private/get_settlement_history_by_currency](https://docs.cdp.coinbase.com/api-reference/trading/private-get_settlement_history_by_currency), [private/get_transaction_log](https://docs.cdp.coinbase.com/api-reference/account-management/private-get_transaction_log) | subaccount_id | — |
