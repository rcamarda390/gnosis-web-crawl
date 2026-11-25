---
title: "Overview: Background and bar coloring"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/visuals/overview
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Overview: Background and bar coloring."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-overview.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-overview-13.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-overview-15.md
---

# Overview

> Source: https://www.tradingview.com/pine-script-docs/visuals/overview · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Overview: Background and bar coloring.

## Background and bar coloring

The [bgcolor()](https://www.tradingview.com/pine-script-reference/v6/#fun_bgcolor) function sets the [background color](by-subject/pine-script-docs/general/pine-script-docs-visuals-backgrounds.md) of the chart space behind a bar, while the [barcolor()](https://www.tradingview.com/pine-script-reference/v6/#fun_barcolor) function sets the [body color](by-subject/pine-script-docs/general/pine-script-docs-visuals-bar-coloring.md) of a candle.

The functions accept both [constant colors](by-subject/pine-script-docs/general/pine-script-docs-visuals-colors.md) and dynamically-calculated colors, so they can use [conditional coloring](by-subject/pine-script-docs/general/pine-script-docs-visuals-colors.md) for bars or backgrounds. For instance, the built-in [Moon Phases](https://www.tradingview.com/support/solutions/43000599884-moon-phases/) indicator uses [bgcolor()](https://www.tradingview.com/pine-script-reference/v6/#fun_bgcolor) to conditionally set the background color of the bars to highlight waxing and waning moon phases:

A [bgcolor()](https://www.tradingview.com/pine-script-reference/v6/#fun_bgcolor) call, like most visuals, affects the script pane by default. It sets the background color behind the main bar series only when it’s overlayed in the main pane — when overlay = true for the script or force_overlay = true for [bgcolor()](https://www.tradingview.com/pine-script-reference/v6/#fun_bgcolor) — otherwise it sets the background for the equivalent space in a separate pane.

By contrast, the [barcolor()](https://www.tradingview.com/pine-script-reference/v6/#fun_barcolor) function always colors the main bar series in the main pane, even when called by a script executing in a separate pane.

As [barcolor()](https://www.tradingview.com/pine-script-reference/v6/#fun_barcolor) only affects the main chart series, scripts cannot use it to alter the colors of new bars or candles created using [plotbar()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotbar) or [plotcandle()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotcandle).

## Background and bar coloring (cont. 1)

This simple example uses arbitrary [bar_index](https://www.tradingview.com/pine-script-reference/v6/#var_bar_index) and price conditions to set conditional background and bar colors:

```
//@version=6
indicator("`bgcolor()` and `barcolor()` demo")

// Plot a new candle series for this script, separate to the main pane. Candles are set to main series OHLC values.
plotcandle(open, high, low, close, color = color.silver)

// Set the background color of the script pane. Color is set conditionally depending on divisibility of `bar_index` by 10 or 6.
bgcolor(bar_index % 10 == 0 ? color.new(color.purple, 60) : bar_index % 6 == 0 ? color.new(color.teal, 60) : na)

// Set the bar color for the main series. Although script executes in a separate pane, this call executes on the main pane.
// Bar's body color is set conditionally to highlight bars with price move of 10 or more.
barcolor(math.abs(close - open) >= 10  ? color.orange : color.white)
```

Note that:
- The script executes in a separate pane, but the [barcolor()](https://www.tradingview.com/pine-script-reference/v6/#fun_barcolor) function colors the main series.
- The [barcolor()](https://www.tradingview.com/pine-script-reference/v6/#fun_barcolor) call does not affect the new candles plotted in the script pane.
