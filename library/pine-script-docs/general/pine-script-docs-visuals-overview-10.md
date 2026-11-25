---
title: "Overview: ​plot()​"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/visuals/overview
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Overview: ​plot()​."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-overview.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-overview-9.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-overview-11.md
---

# Overview

> Source: https://www.tradingview.com/pine-script-docs/visuals/overview · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Overview: ​plot()​.

## ​plot()​

The [plot()](https://www.tradingview.com/pine-script-reference/v6/#fun_plot) function displays a data series across the chart. A single [plot()](https://www.tradingview.com/pine-script-reference/v6/#fun_plot) visual registers one value for every bar in the main series.

Unlike [line and polyline](by-subject/pine-script-docs/general/pine-script-docs-visuals-overview.md) drawings, which connect two or more [chart points](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) independent of the bar series, each data point in a [plot()](https://www.tradingview.com/pine-script-reference/v6/#fun_plot) series relates to a specific chart bar, and only one point can exist per bar within the same plot series. Plotted “int” and “float” series can represent a variety of [constant](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) values, [inputs](by-subject/pine-script-docs/general/pine-script-docs-concepts-inputs.md), built-in series like [close](https://www.tradingview.com/pine-script-reference/v6/#var_close), and dynamically-calculated results like [ta.sma()](https://www.tradingview.com/pine-script-reference/v6/#fun_ta.sma).

The function offers multiple plot styles, including lines, step lines, histograms, areas, crosses, and circles (see the [plot() parameters](by-subject/pine-script-docs/general/pine-script-docs-visuals-plots.md) section of the [Plots](by-subject/pine-script-docs/general/pine-script-docs-visuals-plots.md) page for all available style options). Like other [plot visuals](by-subject/pine-script-docs/general/pine-script-docs-visuals-overview.md), [plot()](https://www.tradingview.com/pine-script-reference/v6/#fun_plot) outputs can display numeric results in locations other than the main chart pane, such as the status line, price scale, and Data Window.

## ​plot()​ (cont. 1)

Most built-in indicators generate plots in their outputs, e.g., [RSI](https://www.tradingview.com/support/solutions/43000502338/), [EMA](https://www.tradingview.com/support/solutions/43000592270/), and [Bollinger Bands](https://www.tradingview.com/support/solutions/43000501840-bollinger-bands-bb/). Indicators can use several plot styles in the same script to display different kinds of data simultaneously, like the [MACD](https://www.tradingview.com/support/solutions/43000502344-macd-moving-average-convergence-divergence/) indicator does with its line and histogram plots:

Scripts can also use [plot()](https://www.tradingview.com/pine-script-reference/v6/#fun_plot) to create horizontal [levels](by-subject/pine-script-docs/general/pine-script-docs-visuals-plots.md) in cases where the dedicated [hline()](https://www.tradingview.com/pine-script-reference/v6/#fun_hline) function is not suitable, for example, to display a dynamically-calculated level, or to create a [fill](by-subject/pine-script-docs/general/pine-script-docs-visuals-fills.md) between a horizontal line and a fluctuating series.

Unlike [plotshape() and plotchar()](by-subject/pine-script-docs/general/pine-script-docs-visuals-overview.md), the [plot()](https://www.tradingview.com/pine-script-reference/v6/#fun_plot) function cannot display text and doesn’t support “bool” series. However, it can create [conditional plots](by-subject/pine-script-docs/general/pine-script-docs-visuals-plots.md) by setting the plot’s series values or colors to [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) on certain bars.
