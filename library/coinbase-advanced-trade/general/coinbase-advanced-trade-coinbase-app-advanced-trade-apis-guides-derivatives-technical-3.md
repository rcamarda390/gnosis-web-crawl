---
title: "Technical Migration Guide: Endpoint mapping"
category: general
audience: agent
tags: ["coinbase-advanced-trade"]
source_url: https://docs.cdp.coinbase.com/coinbase-app/advanced-trade-apis/guides/derivatives/technical
last_reviewed: 2026-11-25
verified_against: "docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25"
task: "Use Technical Migration Guide: Endpoint mapping."
relates_to:
  - by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-guides-derivatives-technical.md
  - by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-guides-derivatives-technical-2.md
---

# Technical Migration Guide

> Source: https://docs.cdp.coinbase.com/coinbase-app/advanced-trade-apis/guides/derivatives/technical · Verified against: docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Technical Migration Guide: Endpoint mapping.

## Endpoint mapping

The protocol changes from REST to JSON-RPC 2.0. Instead of calling a REST path, you call a method by name with a parameters object. Send one request per frame, with no batching and a 32 KB maximum per frame.
| Action | Current API | New API |
| :- | :- | :- |
| \*\*Place order\*\* \*Side becomes the method\* | POST /orders | private/buy, private/sell |
| \*\*Edit order\*\* \*Edit by label supported\* | POST /orders/edit | private/edit, private/edit_by_label |
| \*\*Cancel orders\*\* \*No cancel-by-ID-list; loop, or cancel all\* | POST /orders/batch_cancel | private/cancel, private/cancel_all_\* |
| \*\*Close position\*\* | POST /orders/close_position | private/close_position |
| \*\*Order preview\*\* \*No simulated fills\* | POST /orders/preview | -- |
| \*\*Order history\*\* | GET /orders/historical/batch | private/get_order_history_\* |
| \*\*Order status\*\* | GET /orders/historical/{id} | private/get_order_state |
| \*\*Fills\*\* \*Deribit calls fills "user trades"\* | GET /orders/historical/fills | private/get_user_trades_\* |
| \*\*Positions\*\* \*Filter by currency and kind\* | GET /intx/positions/{uuid} | private/get_positions |
| \*\*Account summary\*\* | GET /intx/portfolio/{uuid} | private/get_account_summary |
| \*\*Margin model\*\* | POST /intx/multi_asset_collateral | private/change_margin_model |
| \*\*Instruments\*\* \*Filter by currency and kind\* | GET /products | public/get_instruments |
| \*\*Order book\*\* | GET /product_book | public/get_order_book |
| \*\*Ticker\*\* | GET /best_bid_ask | public/ticker |
| \*\*Candles\*\* | GET /products/{id}/candles | public/get_tradingview_chart_data |
Method names shown with \* denote a family — for example, private/get_order_history_by_currency and private/get_order_history_by_instrument.

## FAQ

> [accordion] My stop-limit order has two different IDs.
>
> Expected. A stop-limit order yields two IDs across its lifecycle — one before trigger and one after. Track both; do not assume a stable single ID.
> [accordion] Why are my order-type and status values lowercase?
>
> Order-type, time-in-force, and status values are lowercase on the new gateway — for example, status open and filled, not OPEN and FILLED.
> [accordion] What price do stop and take orders trigger on?
>
> Stop and take orders trigger on index_price, mark_price, or last_price — you choose the trigger source per order.
