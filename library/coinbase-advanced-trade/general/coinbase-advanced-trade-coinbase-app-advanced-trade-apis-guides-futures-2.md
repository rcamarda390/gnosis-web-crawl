---
title: "Advanced Trade US Derivatives: Margin Ratio Calculation"
category: general
audience: agent
tags: ["coinbase-advanced-trade"]
source_url: https://docs.cdp.coinbase.com/coinbase-app/advanced-trade-apis/guides/futures
last_reviewed: 2026-11-25
verified_against: "docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25"
task: "Use Advanced Trade US Derivatives: Margin Ratio Calculation."
relates_to:
  - by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-guides-futures.md
---

# Advanced Trade US Derivatives

> Source: https://docs.cdp.coinbase.com/coinbase-app/advanced-trade-apis/guides/futures · Verified against: docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Advanced Trade US Derivatives: Margin Ratio Calculation.

## Margin Ratio Calculation

The margin ratio is computed using the following fields from the [Get Futures Balance Summary](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-api-reference-advanced-trade-api-rest-api-futures-get-futures-balance-summary.md) endpoint:
\* liquidation_threshold
\* available_margin
### Formula
```text theme={null}
margin_ratio = available_margin ÷ liquidation_threshold
```
