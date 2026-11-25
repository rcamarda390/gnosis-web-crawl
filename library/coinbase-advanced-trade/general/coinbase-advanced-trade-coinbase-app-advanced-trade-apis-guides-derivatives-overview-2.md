---
title: "Global Derivatives Overview: What happened at migration"
category: general
audience: agent
tags: ["coinbase-advanced-trade"]
source_url: https://docs.cdp.coinbase.com/coinbase-app/advanced-trade-apis/guides/derivatives/overview
last_reviewed: 2026-11-25
verified_against: "docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25"
task: "Use Global Derivatives Overview: What happened at migration."
relates_to:
  - by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-guides-derivatives-overview.md
  - by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-guides-derivatives-overview-3.md
---

# Global Derivatives Overview

> Source: https://docs.cdp.coinbase.com/coinbase-app/advanced-trade-apis/guides/derivatives/overview · Verified against: docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Global Derivatives Overview: What happened at migration.

## What happened at migration

The migration completed on October 1, 2026. INTX perpetuals trading through the Advanced Trade API ended, and there was no parallel run. An integration that still calls the INTX endpoints to trade must move to the new gateway.
Positions and balances migrated automatically, but open orders did not.
\* \*\*Open orders were cancelled.\*\* Resting orders on International Exchange were cancelled at migration. Re-place any you still need on the new gateway.
\* \*\*Positions were settled and recreated.\*\* Open positions settled at the mark price (PnL crystallized, funding paid), then were recreated at the settlement price on the new platform.
\* \*\*Balances transferred.\*\* Collateral moved to your account on the combined platform.
You may see multiple trade records, a reset of your average entry price, and a small PnL variance around the migration. These are standard migration artifacts. No trading or settlement fees were charged for the migration.

## Funding

Funding stays on Coinbase. Only derivatives \*trading\* moves to the new gateway.
Fund your derivatives portfolio in the same way via the UI or API before you place orders:
\* Retrieve the portfolio's account ID with GET /api/v3/brokerage/portfolios
\* Transfer collateral with POST /api/v3/brokerage/portfolios/move_funds.

## Margin models

You choose a margin model per portfolio, and the choice combines two independent settings.
\* \*\*Cross or segregated.\*\* Cross margin pools collateral across all your positions, so a gain on one cushions a loss on another. Segregated (isolated) margin ring-fences collateral to a single position, so a loss there can't drain the rest of your account.
\* \*\*Portfolio or standard.\*\* Portfolio margin nets the risk of related positions and can lower your total requirement. Standard margin sizes each position's requirement on its own, with no netting.
The four models combine these two settings:
| Model | Plain meaning |
| :- | :- |
| Cross, portfolio margin | Pooled collateral, risk netted across positions |
| Cross, standard margin | Pooled collateral, each position sized on its own |
| Segregated, portfolio margin | Collateral ring-fenced per position, risk netted within it |
| Segregated, standard margin | Collateral ring-fenced per position, each sized on its own |
Set or change your model with private/change_margin_model.

## Order types

Order-type and time-in-force values are renamed and lowercased. The take-profit / stop-loss model also changes shape.
### Order type mapping
| Order type | Current value | New gateway value | Notes |
| :- | :- | :- | :- |
| \*\*Limit\*\* | LIMIT | limit | Direct equivalent |
| \*\*Market\*\* | MARKET | market | Direct equivalent |
| \*\*Stop (market)\*\* | STOP | stop_market | Same behaviour, new name |
| \*\*Stop limit\*\* | STOP_LIMIT | stop_limit | Creates two order IDs (pre- and post-trigger) |
| \*\*Take-profit / stop-loss\*\* | TAKE_PROFIT_STOP_LOSS | take_limit + take_market | Model change — see the [Technical Guide](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-guides-derivatives-technical.md) |
| \*\*Market limit\*\* | — | market_limit | New: fills like market, remainder rests as limit |
| \*\*Trailing stop\*\* | — | trailing_stop | New: stop tracks price by offset |
| \*\*Iceberg\*\* | — | limit + display_amount | New: hides part of a resting limit order; the visible slice refreshes as it fills |
### Time-in-force
| TIF | Current | New gateway | Notes |
| :- | :- | :- | :- |
| \*\*Good-til-cancel\*\* | GTC | good_til_cancelled | Direct equivalent |
| \*\*Immediate-or-cancel\*\* | IOC | immediate_or_cancel | Direct equivalent |
| \*\*Fill-or-kill\*\* | FOK | fill_or_kill | Direct equivalent |
| \*\*Good-til-time\*\* | GTT | No equivalent | Closest is good_til_day (expires at session end). Custom-expiry resting orders are not supported |
| \*\*Good-til-day\*\* | — | good_til_day | New: expires at session end |
