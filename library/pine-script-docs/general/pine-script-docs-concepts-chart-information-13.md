---
title: "Chart information: Symbol information (cont. 7)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/chart-information
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Chart information: Symbol information (cont. 7)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-chart-information.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-chart-information-12.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-chart-information-14.md
---

# Chart information

> Source: https://www.tradingview.com/pine-script-docs/concepts/chart-information · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Chart information: Symbol information (cont. 7).

## Symbol information (cont. 7)

- [syminfo.recommendations_sell](https://www.tradingview.com/pine-script-reference/v6/#var_syminfo.recommendations_sell): Stores the total number of analysts who gave the current instrument a “Sell” rating.
- [syminfo.recommendations_sell_strong](https://www.tradingview.com/pine-script-reference/v6/#var_syminfo.recommendations_sell_strong): Stores the total number of analysts who gave the current instrument a “Strong Sell” rating.
- [syminfo.recommendations_hold](https://www.tradingview.com/pine-script-reference/v6/#var_syminfo.recommendations_hold): Stores the total number of analysts who gave the current instrument a “Hold” rating.
- [syminfo.recommendations_total](https://www.tradingview.com/pine-script-reference/v6/#var_syminfo.recommendations_total): Stores the total number of recommendations for the current instrument.
- [syminfo.recommendations_date](https://www.tradingview.com/pine-script-reference/v6/#var_syminfo.recommendations_date): Stores an “int” UNIX timestamp representing the starting date of the latest set of recommendations for the current instrument.
- [syminfo.target_price_average](https://www.tradingview.com/pine-script-reference/v6/#var_syminfo.target_price_average): Stores the average of the last yearly analyst price targets for the instrument.
- [syminfo.target_price_high](https://www.tradingview.com/pine-script-reference/v6/#var_syminfo.target_price_high): Stores the last highest yearly analyst price target for the instrument.
- [syminfo.target_price_low](https://www.tradingview.com/pine-script-reference/v6/#var_syminfo.target_price_low): Stores the last lowest yearly analyst price target for the instrument.
- [syminfo.target_price_median](https://www.tradingview.com/pine-script-reference/v6/#var_syminfo.target_price_median): Stores the median of the last yearly analyst price targets for the instrument.

## Symbol information (cont. 8)

- [syminfo.target_price_date](https://www.tradingview.com/pine-script-reference/v6/#var_syminfo.target_price_date): Stores an “int” UNIX timestamp representing the starting date of the last analyst price target prediction for the current instrument.
- [syminfo.target_price_estimates](https://www.tradingview.com/pine-script-reference/v6/#var_syminfo.target_price_estimates): Stores the latest total number of analyst price target predictions for the current instrument.

The example script below displays a [table](by-subject/pine-script-docs/general/pine-script-docs-visuals-tables.md) containing a simple summary of symbol and instrument information from the chart. On the first bar, the script creates two “string” [arrays](by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md) using the [array.from](https://www.tradingview.com/pine-script-reference/v6/#fun_array.from) function. The first array contains titles for the table’s first column. The second array contains corresponding strings from multiple syminfo.* variables for the second column. The script iterates through the arrays and populates the cells on each table row within a [for](https://www.tradingview.com/pine-script-reference/v6/#kw_for) loop:
