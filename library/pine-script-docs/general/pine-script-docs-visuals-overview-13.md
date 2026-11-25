---
title: "Overview: ​plotbar()​ and ​plotcandle()​"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/visuals/overview
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Overview: ​plotbar()​ and ​plotcandle()​."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-overview.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-overview-12.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-overview-14.md
---

# Overview

> Source: https://www.tradingview.com/pine-script-docs/visuals/overview · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Overview: ​plotbar()​ and ​plotcandle()​.

## ​plotbar()​ and ​plotcandle()​

The [plotbar()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotbar) and [plotcandle()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotcandle) functions create custom bar or candle sets on the chart. One call to either function registers four values – the bar or candle’s open, high, low, and close values – on every bar of the main chart series. As a result, a single [plotbar()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotbar) or [plotcandle()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotcandle) call generates at least four plots counting towards a script’s total [plot limit](by-subject/pine-script-docs/general/pine-script-docs-writing-limitations.md).

Indicators can use these functions to plot a new series separate from the main series, or to build new visuals for the main series itself, like the built-in [Bollinger Bars](https://www.tradingview.com/support/solutions/43000742575-bollinger-bars/) indicator does to create candles with thicker wicks:

As with other [plot visuals](by-subject/pine-script-docs/general/pine-script-docs-visuals-overview.md), the [plotbar()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotbar) and [plotcandle()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotcandle) outputs can display in other locations: their numeric results in the script’s status line and Data Window (four values per plot) and their latest close value on the price scale.

See the [Bar plotting](by-subject/pine-script-docs/general/pine-script-docs-visuals-bar-plotting.md) page for more information about these functions.

## Horizontal levels

The [hline()](https://www.tradingview.com/pine-script-reference/v6/#fun_hline) function creates a [horizontal level](by-subject/pine-script-docs/general/pine-script-docs-visuals-levels.md) across the script pane at a defined price. The horizontal level extends fully across the visible space of the chart in both directions.

Unlike other [plot visuals](by-subject/pine-script-docs/general/pine-script-docs-visuals-overview.md), a horizontal level’s only output is the line drawn in the script pane; it does not display values in the status line, price scale, or Data Window.

This visual element is useful for displaying minimum or maximum prices, thresholds, or support and resistance levels. Many built-in indicators like [RSI](https://www.tradingview.com/support/solutions/43000502338-relative-strength-index-rsi/), [CCI](https://www.tradingview.com/support/solutions/43000502001-commodity-channel-index-cci/), and [Stochastic](https://www.tradingview.com/support/solutions/43000502332-stochastic-stoch/) use horizontal levels to represent fixed boundaries for oscillator plots. For example, in the RSI indicator, the horizontal levels are upper and lower bands that represent the oversold and overbought boundaries:

Some built-in indicators also use horizontal levels with [fills](by-subject/pine-script-docs/general/pine-script-docs-visuals-fills.md) to create colored bands, which can help to visually distinguish the typical value ranges from outlier ranges, as seen above.

A horizontal level uses a single, fixed price value, so it cannot use a dynamically-calculated value or a “series” type like [close](https://www.tradingview.com/pine-script-reference/v6/#var_close). Instead, scripts can use [plot()](https://www.tradingview.com/pine-script-reference/v6/#fun_plot) to produce similar horizontal lines for dynamically-calculated [levels](by-subject/pine-script-docs/general/pine-script-docs-visuals-plots.md).

## Horizontal levels (cont. 1)

Because an [hline()](https://www.tradingview.com/pine-script-reference/v6/#fun_hline) call plots only a fixed level in a single color, it is often more performant than similar [plot()](https://www.tradingview.com/pine-script-reference/v6/#fun_plot) lines. Adding a horizontal level does not count towards a script’s [plot limit](by-subject/pine-script-docs/general/pine-script-docs-writing-limitations.md) because the [hline()](https://www.tradingview.com/pine-script-reference/v6/#fun_hline) function doesn’t create a plot series internally or externally to generate its visual output.
