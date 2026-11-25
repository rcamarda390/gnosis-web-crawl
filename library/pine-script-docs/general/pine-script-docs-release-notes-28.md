---
title: "Release notes: July 2022 (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/release-notes
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Release notes: July 2022 (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-release-notes.md
  - by-subject/pine-script-docs/general/pine-script-docs-release-notes-27.md
  - by-subject/pine-script-docs/general/pine-script-docs-release-notes-29.md
---

# Release notes

> Source: https://www.tradingview.com/pine-script-docs/release-notes · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Release notes: July 2022 (cont. 1).

## July 2022 (cont. 1)

Four new arguments were added, complementing the previously available [display.all](https://www.tradingview.com/pine-script-reference/v5/#const_display.all) and [display.none](https://www.tradingview.com/pine-script-reference/v5/#const_display.none):
- [display.data_window](https://www.tradingview.com/pine-script-reference/v5/#const_display.data_window) displays the plot values in the Data Window, one of the items available from the chart's right sidebar.
- [display.pane](https://www.tradingview.com/pine-script-reference/v5/#const_display.pane) displays the plot in the pane where the script resides, as defined in with the overlay parameter of the script's [indicator()](https://www.tradingview.com/pine-script-reference/v5/#fun_indicator), [strategy()](https://www.tradingview.com/pine-script-reference/v5/#fun_strategy), or [library()](https://www.tradingview.com/pine-script-reference/v5/#fun_library) declaration statement.
- [display.price_scale](https://www.tradingview.com/pine-script-reference/v5/#const_display.price_scale) controls the display of the plot's label and price in the price scale, if the chart's settings allow them.
- [display.status_line](https://www.tradingview.com/pine-script-reference/v5/#const_display.status_line) displays the plot values in the script's status line, next to the script's name on the chart, if the chart's settings allow them.

The display parameter supports the addition and subtraction of its arguments:
- display.all - display.status_line will display the plot's information everywhere except in the script's status line.
- display.price_scale + display.status_line will display the plot in the price scale and status line only.

## June 2022

The behavior of the argument used with the qty_percent parameter of [strategy.exit()](https://www.tradingview.com/pine-script-reference/v5/#fun_strategy.exit) has changed. Previously, the percentages used on successive exit orders of the same position were calculated from the remaining position at any given time. Instead, the percentages now always apply to the initial position size. When executing the following strategy, for example:

```
//@version=5
strategy("strategy.exit() example", overlay = true)
strategy.entry("Long", strategy.long, qty = 100)
strategy.exit("Exit Long1", "Long", trail_points = 50, trail_offset = 0, qty_percent = 20)
strategy.exit("Exit Long2", "Long", trail_points = 100, trail_offset = 0, qty_percent = 20)
```

20% of the initial position will be closed on each [strategy.exit()](https://www.tradingview.com/pine-script-reference/v5/#fun_strategy.exit) call. Before, the first call would exit 20% of the initial position, and the second would exit 20% of the remaining 80% of the position, so only 16% of the initial position.

Two new parameters for the built-in [ta.vwap()](https://www.tradingview.com/pine-script-reference/v5/#fun_ta.vwap) function were added:
- anchor - Specifies the condition that triggers the reset of VWAP calculations. When true, calculations reset; when false, calculations proceed using the values accumulated since the previous reset.
- stdev_mult - If specified, the [ta.vwap()](https://www.tradingview.com/pine-script-reference/v5/#fun_ta.vwap) calculates the standard deviation bands based on the main VWAP series and returns a [vwap, upper_band, lower_band] tuple.
