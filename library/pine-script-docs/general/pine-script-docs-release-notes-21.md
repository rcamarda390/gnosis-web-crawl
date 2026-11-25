---
title: "Release notes: January 2024 (cont. 2)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/release-notes
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Release notes: January 2024 (cont. 2)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-release-notes.md
  - by-subject/pine-script-docs/general/pine-script-docs-release-notes-20.md
  - by-subject/pine-script-docs/general/pine-script-docs-release-notes-22.md
---

# Release notes

> Source: https://www.tradingview.com/pine-script-docs/release-notes · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Release notes: January 2024 (cont. 2).

## January 2024 (cont. 2)

Recommendations:
- [syminfo.recommendations_buy](https://www.tradingview.com/pine-script-reference/v5/#var_syminfo.recommendations_buy) - The number of analysts who gave the current symbol a “Buy” rating.
- [syminfo.recommendations_buy_strong](https://www.tradingview.com/pine-script-reference/v5/#var_syminfo.recommendations_buy_strong) - The number of analysts who gave the current symbol a “Strong Buy” rating.
- [syminfo.recommendations_date](https://www.tradingview.com/pine-script-reference/v5/#var_syminfo.recommendations_date) - The starting date of the last set of recommendations for the current symbol.
- [syminfo.recommendations_hold](https://www.tradingview.com/pine-script-reference/v5/#var_syminfo.recommendations_hold) - The number of analysts who gave the current symbol a “Hold” rating.
- [syminfo.recommendations_total](https://www.tradingview.com/pine-script-reference/v5/#var_syminfo.recommendations_total) - The total number of recommendations for the current symbol.
- [syminfo.recommendations_sell](https://www.tradingview.com/pine-script-reference/v5/#var_syminfo.recommendations_sell) - The number of analysts who gave the current symbol a “Sell” rating.
- [syminfo.recommendations_sell_strong](https://www.tradingview.com/pine-script-reference/v5/#var_syminfo.recommendations_sell_strong) - The number of analysts who gave the current symbol a “Strong Sell” rating.

## December 2023

We've added format and precision parameters to all plot*() functions, allowing indicators and strategies to selectively apply formatting and decimal precision settings to plotted results in the chart pane's y-axis, the script's status line, and the Data Window. The arguments passed to these parameters supersede the values in the [indicator()](https://www.tradingview.com/pine-script-reference/v5/#fun_indicator) and [strategy()](https://www.tradingview.com/pine-script-reference/v5/#fun_strategy) functions. Both are optional. The defaults for these parameters are the same as the values specified in the script's declaration statement.

For example:

```
//@version=5
indicator("My script", format = format.percent, precision = 4)

plot(close, format = format.price)           // Price format with 4-digit precision.
plot(100 * bar_index / close, precision = 2) // Percent format with 2-digit precision.
```
