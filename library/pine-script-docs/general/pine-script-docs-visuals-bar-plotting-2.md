---
title: "Bar plotting: Plotting candles with ​plotcandle()​ (cont. 2)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/visuals/bar-plotting
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Bar plotting: Plotting candles with ​plotcandle()​ (cont. 2)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-bar-plotting.md
---

# Bar plotting

> Source: https://www.tradingview.com/pine-script-docs/visuals/bar-plotting · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Bar plotting: Plotting candles with ​plotcandle()​ (cont. 2).

## Plotting candles with ​plotcandle()​ (cont. 2)

Note that:
- We set the behind_chart parameter of the [indicator()](https://www.tradingview.com/pine-script-reference/v6/#fun_indicator) declaration to false. This causes our script’s candles to appear on top of the chart’s candles. Selecting “Visual Order/Bring to Front” from the script’s “More” menu achieves the same result.
- The script displays candles only when two conditions are met:
  - The chart is using an intraday timeframe (see the check on timeframe.isintraday in the [plotcandle()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotcandle) call). We do this because it’s not useful to show a daily value on timeframes higher or equal to 1D.
  - The [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request%7Bdot%7Dsecurity) function returns non [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) values (see gaps = barmerge.gaps_on in the function call).
- We use a tuple ([open, high, low, close]) with [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request%7Bdot%7Dsecurity) to fetch four values in one call.
- We create a lighter transparency for the body of our candles in the bodyColor variable initialization, so they don’t obstruct the chart’s candles.

## Plotting bars with ​plotbar()​

The signature of [plotbar()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotbar) is:

```

plotbar(open, high, low, close, title, color, editable, show_last, display, force_overlay) → void
```

Note that [plotbar()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotbar) has no parameter for bordercolor or wickcolor, as there are no borders or wicks on conventional bars.

This plots conventional bars using the same coloring logic as in the second example of the previous section:

```
//@version=6
indicator("Dual-color bars")
paletteColor = close >= open ? color.lime : color.red
plotbar(open, high, low, close, color = paletteColor)
```

 [

Previous

####   Bar coloring  ](/pine-script-docs/visuals/bar-coloring) [

Next

####  Colors   ](/pine-script-docs/visuals/colors)

## On this page[

- Introduction](#introduction)[
- Plotting candles with plotcandle()](#plotting-candles-with-plotcandle)[
- Plotting bars with plotbar()](#plotting-bars-with-plotbar)
