---
title: "Advanced Trade API FAQ: Advanced Trade API FAQ (continued 2)"
category: general
audience: agent
tags: ["coinbase-advanced-trade"]
source_url: https://docs.cdp.coinbase.com/coinbase-app/advanced-trade-apis/faq
last_reviewed: 2026-11-25
verified_against: "docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25"
task: "Use Advanced Trade API FAQ: Advanced Trade API FAQ (continued 2)."
relates_to:
  - by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-faq.md
---

# Advanced Trade API FAQ

> Source: https://docs.cdp.coinbase.com/coinbase-app/advanced-trade-apis/faq · Verified against: docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Advanced Trade API FAQ: Advanced Trade API FAQ (continued 2).

## Advanced Trade API FAQ (continued 2)

When you place an order and receive a response indicating "success": true along with "failure_reason": "UNKNOWN_FAILURE_REASON", it means that your order was successfully accepted despite the confusing failure reason message. The "failure_reason" field can be ignored in this context as the success status confirms that the order was processed correctly.
Here is an example of a successful order placement with an UNKNOWN_FAILURE_REASON:
```json lines wrap theme={null}
{
"success": true,
"failure_reason": "UNKNOWN_FAILURE_REASON",
"order_id": "62475e97-7485-45eb-a5ac-594805fa2748",
"success_response": {
"order_id": "62475e97-7485-45eb-a5ac-594805fa2748",
"product_id": "BTC-USD",
"side": "BUY",
"client_order_id": "12345678"
},
"order_configuration": {
"market_market_ioc": {
"quote_size": "1.0"
}
}
}
```
In this example, the "success": true confirms that the order was placed successfully. The "UNKNOWN_FAILURE_REASON" does not indicate an issue with the order itself and can be disregarded.
### Why am I receiving an UNKNOWN value within the warning key in a response and what does it mean?
UNKNOWN is the default response for the warning key within responses and can therefore be seen as \*\*no warning\*\* being returned.
### Why am I receiving PREVIEW_INVALID_BASE_SIZE_TOO_SMALL on my perpetual order?
All perpetual orders are subject to a 10 USDC min notional value.
### What is the difference between my Advanced Trade accounts and my Coinbase App accounts?
Advanced Trade accounts and Coinbase App accounts are tied to the same balances, but Advanced Trade include futures, perpetuals, and margin accounts whereas Coinbase App does not.
### Why am I receiving an Unsupported account in this conversion when using the Advanced Trade Converts Endpoints?
Currently the converts endpoints only supports USD <-> USDC, USD <-> PYUSD, and EUR <-> EURC conversions
