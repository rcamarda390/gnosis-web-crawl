---
title: "Advanced Trade API Sandbox"
category: general
audience: agent
tags: ["coinbase-advanced-trade"]
source_url: https://docs.cdp.coinbase.com/coinbase-app/advanced-trade-apis/sandbox
last_reviewed: 2026-11-25
verified_against: "docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25"
task: "Use Advanced Trade API Sandbox."
relates_to:
  - by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-sandbox-2.md
---

# Advanced Trade API Sandbox

> Source: https://docs.cdp.coinbase.com/coinbase-app/advanced-trade-apis/sandbox · Verified against: docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Advanced Trade API Sandbox.

Advanced Trade API offers a static sandbox environment and its use cases are:
\* Users can make API requests to Advanced sandbox API without authentication.
\* Users can make API requests to the sandbox and get the same formatted responses as production.
\* All responses are static and pre-defined.
\* Set custom request header "X-Sandbox:" to trigger pre-defined variance in some endpoints.

## Advanced Trade Sandbox Endpoints

Advanced Trade sandbox endpoint URL: \*\*https://api-sandbox.coinbase.com/api/v3/brokerage/{resource}\*\*
> [!NOTE]
>
> Only Accounts and Orders related endpoints are currently available in the sandbox. All responses are mocked but have the same format as production.

## Endpoints

The following table shows available Endpoints.
| API | Method | Resource |
| :- | :- | :- |
| [List Accounts](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-api-reference-advanced-trade-api-rest-api-accounts-list-accounts.md) | GET | /accounts |
| [Get Account](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-api-reference-advanced-trade-api-rest-api-accounts-get-account.md) | GET | /accounts/{account_id} |
| [Create Order](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-api-reference-advanced-trade-api-rest-api-orders-create-order.md) | POST | /orders |
| [Cancel Orders](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-api-reference-advanced-trade-api-rest-api-orders-cancel-order.md) | POST | /orders/batch_cancel |
| [Edit Order](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-api-reference-advanced-trade-api-rest-api-orders-edit-order.md) | POST | /orders/edit |
| [Edit Order Preview](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-api-reference-advanced-trade-api-rest-api-orders-edit-order-preview.md) | POST | /orders/edit_preview |
| [List Orders](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-api-reference-advanced-trade-api-rest-api-orders-list-orders.md) | GET | /orders/historical/batch |
| [List Fills](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-api-reference-advanced-trade-api-rest-api-orders-list-fills.md) | GET | /orders/historical/fills |
| [Get Order](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-api-reference-advanced-trade-api-rest-api-orders-get-order.md) | GET | /orders/historical/{order_id} |
| [Preview Order](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-api-reference-advanced-trade-api-rest-api-orders-preview-orders-2.md) | POST | /orders/preview |
| [Close Position](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-api-reference-advanced-trade-api-rest-api-orders-close-position.md) | POST | /orders/close_position |
| [List Portfolios](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-api-reference-advanced-trade-api-rest-api-portfolios-list-portfolios.md) | GET | /portfolios |
| [Allocate Portfolio](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-api-reference-advanced-trade-api-rest-api-perpetuals-allocate-portfolio.md) | POST | intx/allocate |
