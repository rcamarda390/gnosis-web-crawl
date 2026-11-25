---
title: "Advanced Trade API Sandbox: Endpoints (cont. 1)"
category: general
audience: agent
tags: ["coinbase-advanced-trade"]
source_url: https://docs.cdp.coinbase.com/coinbase-app/advanced-trade-apis/sandbox
last_reviewed: 2026-11-25
verified_against: "docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25"
task: "Use Advanced Trade API Sandbox: Endpoints (cont. 1)."
relates_to:
  - by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-sandbox.md
  - by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-sandbox-3.md
---

# Advanced Trade API Sandbox

> Source: https://docs.cdp.coinbase.com/coinbase-app/advanced-trade-apis/sandbox · Verified against: docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Advanced Trade API Sandbox: Endpoints (cont. 1).

## Endpoints (cont. 1)

| [Get Perpetuals Portfolio Summary](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-api-reference-advanced-trade-api-rest-api-perpetuals-get-perpetuals-portfolio-summary.md) | GET | /intx/portfolio/{portfolio_uuid} |
| [List Perpetuals Positions](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-api-reference-advanced-trade-api-rest-api-perpetuals-list-perpetuals-positions.md) | GET | /intx/positions/{portfolio_uuid} |
| [Get Perpetuals Position](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-api-reference-advanced-trade-api-rest-api-perpetuals-get-perpetuals-position.md) | GET | /intx/positions/{portfolio_uuid}/{symbol} |
| [Get Portfolios Balances](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-api-reference-advanced-trade-api-rest-api-perpetuals-get-portfolio-balances.md) | GET | /intx/balances/{portfolio_uuid} |
| [Opt In or Out of Multi Asset Collateral](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-api-reference-advanced-trade-api-rest-api-perpetuals-opt-in-or-out.md) | POST | /intx/multi_asset_collateral |
The following table shows Endpoints with available request parameters.
| API | Method | Resource | Request Parameters |
| :- | :- | :- | :- |
| [Get Account](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-api-reference-advanced-trade-api-rest-api-accounts-get-account.md) | GET | /accounts/{account_id} | \*\*account\_id\*\* retrieved from [List Accounts](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-api-reference-advanced-trade-api-rest-api-accounts-list-accounts.md) |
| [Get Order](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-api-reference-advanced-trade-api-rest-api-orders-get-order.md) | GET | /orders/historical/{order_id} | \*\*order\_id\*\*: retrieved from [List Orders](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-api-reference-advanced-trade-api-rest-api-orders-list-orders.md) |
| [List Orders](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-api-reference-advanced-trade-api-rest-api-orders-list-orders.md) | GET | /orders/historical/batch | \*\*order\_status\*\*: CANCELLED/OPEN |

## Endpoints (cont. 2)

| [List Portfolios](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-api-reference-advanced-trade-api-rest-api-portfolios-list-portfolios.md) | GET | /portfolios | \*\*portfolio\_type\*\*: DEFAULT/CONSUMER/INTX |
| [Allocate Portfolio](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-api-reference-advanced-trade-api-rest-api-perpetuals-allocate-portfolio.md) | POST | intx/allocate | \*\*portfolio\_uuid\*\*: retrieved from [List Portfolios](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-api-reference-advanced-trade-api-rest-api-portfolios-list-portfolios.md) |
| [Get Perpetuals Portfolio Summary](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-api-reference-advanced-trade-api-rest-api-perpetuals-get-perpetuals-portfolio-summary.md) | GET | /intx/portfolio/{portfolio_uuid} | \*\*portfolio\_uuid\*\*: retrieved from [List Portfolios](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-api-reference-advanced-trade-api-rest-api-portfolios-list-portfolios.md) |
| [List Perpetuals Positions](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-api-reference-advanced-trade-api-rest-api-perpetuals-list-perpetuals-positions.md) | GET | /intx/positions/{portfolio_uuid} | \*\*portfolio\_uuid\*\*: retrieved from [List Portfolios](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-api-reference-advanced-trade-api-rest-api-portfolios-list-portfolios.md) |
| [Get Perpetuals Position](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-api-reference-advanced-trade-api-rest-api-perpetuals-get-perpetuals-position.md) | GET | /intx/positions/{portfolio_uuid}/{symbol} | \*\*portfolio\_uuid\*\*: retrieved from [List Portfolios](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-api-reference-advanced-trade-api-rest-api-portfolios-list-portfolios.md) \*\*symbol\*\*: e.g. ETH-PERP-INTX |
| [Get Portfolios Balances](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-api-reference-advanced-trade-api-rest-api-perpetuals-get-portfolio-balances.md) | GET | /intx/balances/{portfolio_uuid} | \*\*portfolio\_uuid\*\*: retrieved from [List Portfolios](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-api-reference-advanced-trade-api-rest-api-portfolios-list-portfolios.md) |
