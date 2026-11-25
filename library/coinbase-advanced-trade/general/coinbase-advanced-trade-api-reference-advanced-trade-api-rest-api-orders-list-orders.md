---
title: "List Orders"
category: general
audience: agent
tags: ["coinbase-advanced-trade"]
source_url: https://docs.cdp.coinbase.com/api-reference/advanced-trade-api/rest-api/orders/list-orders
last_reviewed: 2026-11-25
verified_against: "docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25"
task: "Use List Orders."
relates_to:
  - by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-api-reference-advanced-trade-api-rest-api-orders-list-orders-2.md
---

# List Orders

> Source: https://docs.cdp.coinbase.com/api-reference/advanced-trade-api/rest-api/orders/list-orders · Verified against: docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use List Orders.

> Get a list of orders filtered by optional query parameters (product_ids, order_status, etc.).
\*\*Equities:\*\* Set product_type to EQUITY to return only equity orders. Each equity order includes its time in force in displayed_order_config and execution session in equity_trading_session.
