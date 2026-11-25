---
title: "Overview: ​behind_chart​"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/visuals/overview
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Overview: ​behind_chart​."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-overview.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-overview-3.md
---

# Overview

> Source: https://www.tradingview.com/pine-script-docs/visuals/overview · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Overview: ​behind_chart​.

## ​behind_chart​

The behind_chart parameter specifies whether a script’s visuals appear behind or in front of the main chart series. By default, its value is true, so visuals overlayed in the main pane appear behind the chart bars. When behind_chart is false, visuals appear in front of the bars, which may obscure bars, depending on the type of visual and its color transparency:

## Changing settings

To adjust the visual settings of a script on the chart, click the “More” menu (three dots icon) in the script’s status line. Options are available to adjust the script’s visual order, move it to another pane, and change its y-axis scale:

NoticeScripts evaluate the visual settings in the [indicator()](https://www.tradingview.com/pine-script-reference/v6/#fun_indicator) or [strategy()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy) declaration statement only once, when the script first loads on the chart. Updating parameters like overlay or scale in the code of a script instance that is already active on the chart does not update its existing display. Add a new script instance to the chart to apply updated visual settings.

## Plot visuals

The outputs of the following functions are classified as plot visuals:
- All plot*() functions:
  - Data series [plots](by-subject/pine-script-docs/general/pine-script-docs-visuals-plots.md) using [plot()](https://www.tradingview.com/pine-script-reference/v6/#fun_plot)
  - [Shape](by-subject/pine-script-docs/general/pine-script-docs-visuals-text-and-shapes.md) plots using [plotshape()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotshape)
  - [Character](by-subject/pine-script-docs/general/pine-script-docs-visuals-text-and-shapes.md) plots using [plotchar()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotchar)
  - [Arrow](by-subject/pine-script-docs/general/pine-script-docs-visuals-text-and-shapes.md) plots using [plotarrow()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotarrow)
  - [Bar](by-subject/pine-script-docs/general/pine-script-docs-visuals-bar-plotting.md) plots using [plotbar()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotbar)
  - [Candle](by-subject/pine-script-docs/general/pine-script-docs-visuals-bar-plotting.md) plots using [plotcandle()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotcandle)
- [Bar coloring](by-subject/pine-script-docs/general/pine-script-docs-visuals-bar-coloring.md) using [barcolor()](https://www.tradingview.com/pine-script-reference/v6/#fun_barcolor)
- [Background coloring](by-subject/pine-script-docs/general/pine-script-docs-visuals-backgrounds.md) using [bgcolor()](https://www.tradingview.com/pine-script-reference/v6/#fun_bgcolor)
- [Horizontal levels](by-subject/pine-script-docs/general/pine-script-docs-visuals-levels.md) using [hline()](https://www.tradingview.com/pine-script-reference/v6/#fun_hline)
- [Fills](by-subject/pine-script-docs/general/pine-script-docs-visuals-fills.md) for plots and horizontal levels using [fill()](https://www.tradingview.com/pine-script-reference/v6/#fun_fill)

## Plot visuals (cont. 1)

Plots are serial visuals that always return a result on each bar – although the result can be [na](https://www.tradingview.com/pine-script-reference/v6/#var_na). One plot therefore forms a series. By contrast, [drawing visuals](by-subject/pine-script-docs/general/pine-script-docs-visuals-overview.md) instantiate individual objects. A single plot visual function call can display results on all the bars in the main series, no matter how many bars display in the series, while drawings adhere to a [drawing limit](by-subject/pine-script-docs/general/pine-script-docs-writing-limitations.md) of approximately ~500 objects.

A script creates plot visuals sequentially as it executes across the chart bars, so it cannot draw them into the past or future all at once like drawings. For example, plot(close) plots the current [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) on the current bar. Pine’s [execution model](by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md) then repeats this for every bar in the dataset.

Scripts create plots with [offsets](by-subject/pine-script-docs/general/pine-script-docs-visuals-plots.md) in exactly the same way. They appear to end at past or future bars because the script executes the same plot call on each bar and simply displays each result the same fixed number of bars forwards or backwards.
