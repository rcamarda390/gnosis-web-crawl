---
title: "Advanced Trade API Sandbox: Endpoints (cont. 3)"
category: general
audience: agent
tags: ["coinbase-advanced-trade"]
source_url: https://docs.cdp.coinbase.com/coinbase-app/advanced-trade-apis/sandbox
last_reviewed: 2026-11-25
verified_against: "docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25"
task: "Use Advanced Trade API Sandbox: Endpoints (cont. 3)."
relates_to:
  - by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-sandbox.md
  - by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-sandbox-2.md
---

# Advanced Trade API Sandbox

> Source: https://docs.cdp.coinbase.com/coinbase-app/advanced-trade-apis/sandbox · Verified against: docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Advanced Trade API Sandbox: Endpoints (cont. 3).

## Endpoints (cont. 3)

| [Opt In or Out of Multi Asset Collateral](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-api-reference-advanced-trade-api-rest-api-perpetuals-opt-in-or-out.md) | POST | /intx/multi_asset_collateral | \*\*portfolio\_uuid\*\*: retrieved from [List Portfolios](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-api-reference-advanced-trade-api-rest-api-portfolios-list-portfolios.md) |
The following table shows available Endpoints returning error responses with required headers.
| API | Method | Resource | Error | Header |
| :- | :- | :- | :- | :- |
| [Create Order](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-api-reference-advanced-trade-api-rest-api-orders-create-order.md) | POST | /orders | INSUFFICIENT\_FUND | "X-Sandbox: PostOrder\_insufficient\_fund" |
| [Cancel Orders](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-api-reference-advanced-trade-api-rest-api-orders-cancel-order.md) | POST | /orders/batch_cancel | UNKNOWN\_CANCEL\_ORDER | "X-Sandbox: CancelOrders\_failure" |
| [Edit Order](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-api-reference-advanced-trade-api-rest-api-orders-edit-order.md) | POST | /orders/edit | ORDER\_NOT\_FOUND | "X-Sandbox: EditOrder\_failure" |
| [Edit Order Preview](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-api-reference-advanced-trade-api-rest-api-orders-edit-order-preview.md) | POST | /orders/edit_preview | ORDER\_NOT\_FOUND | "X-Sandbox: PreviewEditOrder\_failure" |
| [Preview Order](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-api-reference-advanced-trade-api-rest-api-orders-preview-orders-2.md) | POST | /orders/preview | PREVIEW\_INSUFFICIENT\_FUND | "X-Sandbox: PreviewOrder\_insufficient\_fund" |
\*\*See Also:\*\*
\* [REST Endpoints](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-rest-api.md)
