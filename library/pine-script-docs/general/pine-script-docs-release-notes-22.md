---
title: "Release notes: November 2023"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/release-notes
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Release notes: November 2023."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-release-notes.md
  - by-subject/pine-script-docs/general/pine-script-docs-release-notes-21.md
  - by-subject/pine-script-docs/general/pine-script-docs-release-notes-23.md
---

# Release notes

> Source: https://www.tradingview.com/pine-script-docs/release-notes · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Release notes: November 2023.

## November 2023

We've added the following variables and functions to the strategy.* namespace:
- [strategy.grossloss_percent](https://www.tradingview.com/pine-script-reference/v5/#var_strategy.grossloss_percent) - The total gross loss value of all completed losing trades, expressed as a percentage of the initial capital.
- [strategy.grossprofit_percent](https://www.tradingview.com/pine-script-reference/v5/#var_strategy.grossprofit_percent) - The total gross profit value of all completed winning trades, expressed as a percentage of the initial capital.
- [strategy.max_runup_percent](https://www.tradingview.com/pine-script-reference/v5/#var_strategy.max_runup_percent) - The maximum rise from a trough in the equity curve, expressed as a percentage of the trough value.
- [strategy.max_drawdown_percent](https://www.tradingview.com/pine-script-reference/v5/#var_strategy.max_drawdown_percent) - The maximum drop from a peak in the equity curve, expressed as a percentage of the peak value.
- [strategy.netprofit_percent](https://www.tradingview.com/pine-script-reference/v5/#var_strategy.netprofit_percent) - The total value of all completed trades, expressed as a percentage of the initial capital.
- [strategy.openprofit_percent](https://www.tradingview.com/pine-script-reference/v5/#var_strategy.openprofit_percent) - The current unrealized profit or loss for all open positions, expressed as a percentage of realized equity.
- [strategy.closedtrades.max_drawdown_percent()](https://www.tradingview.com/pine-script-reference/v5/#fun_strategy.closedtrades.max_drawdown_percent) - Returns the maximum drawdown of the closed trade, i.e., the maximum possible loss during the trade, expressed as a percentage.
- [strategy.closedtrades.max_runup_percent()](https://www.tradingview.com/pine-script-reference/v5/#fun_strategy.closedtrades.max_runup_percent) - Returns the maximum run-up of the closed trade, i.e., the maximum possible profit during the trade, expressed as a percentage.

## November 2023 (cont. 1)

- [strategy.closedtrades.profit_percent()](https://www.tradingview.com/pine-script-reference/v5/#fun_strategy.closedtrades.profit_percent) - Returns the profit/loss value of the closed trade, expressed as a percentage. Losses are expressed as negative values.
- [strategy.opentrades.max_drawdown_percent()](https://www.tradingview.com/pine-script-reference/v5/#fun_strategy.opentrades.max_drawdown_percent) - Returns the maximum drawdown of the open trade, i.e., the maximum possible loss during the trade, expressed as a percentage.
- [strategy.opentrades.max_runup_percent()](https://www.tradingview.com/pine-script-reference/v5/#fun_strategy.opentrades.max_runup_percent) - Returns the maximum run-up of the open trade, i.e., the maximum possible profit during the trade, expressed as a percentage.
- [strategy.opentrades.profit_percent()](https://www.tradingview.com/pine-script-reference/v5/#fun_strategy.opentrades.profit_percent) - Returns the profit/loss of the open trade, expressed as a percentage. Losses are expressed as negative values.

## October 2023

#### Pine Script Polylines

Polylines are drawings that sequentially connect the coordinates from an [array](https://www.tradingview.com/pine-script-reference/v5/#type_array) of up to 10,000 [chart points](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) using straight or curved line segments, allowing scripts to draw custom formations that are difficult or impossible to achieve using [line](https://www.tradingview.com/pine-script-reference/v5/#type_line) or [box](https://www.tradingview.com/pine-script-reference/v5/#type_box) objects. To learn more about this new drawing type, see the [Polylines](by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md) section of our User Manual's page on [Lines and boxes](by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md).
