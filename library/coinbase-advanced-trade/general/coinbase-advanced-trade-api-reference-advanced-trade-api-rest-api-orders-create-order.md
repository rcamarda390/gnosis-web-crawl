---
title: "Create Order"
category: general
audience: agent
tags: ["coinbase-advanced-trade"]
source_url: https://docs.cdp.coinbase.com/api-reference/advanced-trade-api/rest-api/orders/create-order
last_reviewed: 2026-11-25
verified_against: "docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25"
task: "Use Create Order."
relates_to:
  - by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-api-reference-advanced-trade-api-rest-api-orders-create-order-2.md
---

# Create Order

> Source: https://docs.cdp.coinbase.com/api-reference/advanced-trade-api/rest-api/orders/create-order · Verified against: docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Create Order.

> Create an order with a specified product_id, side, and order_configuration.
\*\*Equities:\*\* Use the canonical product_id returned by the Products API, not the display ticker. Include equity_order_metadata to select the trading session and time in force. Use market_market_ioc with MARKET_GFD for market orders, which are supported only during the normal session. Use limit_limit_gtc with LIMIT_GFD or LIMIT_GTC for limit orders. In pre-market, after-hours, overnight, or multi-session trading, specify a positive whole-share base_size; quote_size and fractional sizing are not supported. Attached orders are not supported for equities.
