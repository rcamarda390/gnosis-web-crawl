---
title: "Advanced Trade Portfolios"
category: general
audience: agent
tags: ["coinbase-advanced-trade"]
source_url: https://docs.cdp.coinbase.com/coinbase-app/advanced-trade-apis/guides/portfolios
last_reviewed: 2026-11-25
verified_against: "docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25"
task: "Use Advanced Trade Portfolios."
relates_to:
---

# Advanced Trade Portfolios

> Source: https://docs.cdp.coinbase.com/coinbase-app/advanced-trade-apis/guides/portfolios · Verified against: docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Advanced Trade Portfolios.

Advanced Trade API supports trading in [multiple portfolios](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-api-reference-advanced-trade-api-rest-api-portfolios-list-portfolios.md). Portfolios let you create new trading environments and segregate trading strategies, or operate multiple managed accounts. Transfers between portfolios are instantaneous and free.

## Max Number

The maximum number of portfolios allowed is 100.

## Creating Portfolios

Create portfolios by API with [Create Portfolio](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-api-reference-advanced-trade-api-rest-api-portfolios-create-portfolio.md), or on coinbase.com: go to \*\*Portfolio\*\* > \*\*Spot\*\* on [Coinbase Advanced](https://www.coinbase.com/advanced-portfolio/spot), open the \*\*All portfolios\*\* dropdown above your balance, and select \*\*New portfolio\*\*. The same dropdown lists all of your portfolios.

## API Keys

For each portfolio, you must create a dedicated API key in Coinbase Developer Platform (CDP).
Your existing API keys will authenticate all portfolio APIs; however, to limit access to your portfolios, you must use a new [CDP API key](https://docs.cdp.coinbase.com/coinbase-app/authentication-authorization/api-key-authentication.md). Each API key is scoped to specific portfolio and, unless otherwise noted, can only view and create data that belongs to its own portfolio.

## Deleting Portfolios

Portfolios can be deleted by API only. See [Delete Portfolio](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-api-reference-advanced-trade-api-rest-api-portfolios-delete-portfolio.md). They can be viewed in a read-only state at [coinbase.com/advanced-trade](https://www.coinbase.com/advanced-trade).
