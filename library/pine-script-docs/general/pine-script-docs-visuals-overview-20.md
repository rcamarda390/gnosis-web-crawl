---
title: "Overview: Tables (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/visuals/overview
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Overview: Tables (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-overview.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-overview-19.md
---

# Overview

> Source: https://www.tradingview.com/pine-script-docs/visuals/overview · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Overview: Tables (cont. 1).

## Tables (cont. 1)

Unlike for [lines](by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md), [boxes](by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md), and [labels](by-subject/pine-script-docs/general/pine-script-docs-visuals-text-and-shapes.md), scripts cannot use getter functions to retrieve properties for tables drawn on the chart. To refer to an attribute of a table later in a script, first store the value in a separate variable.

The Performance indicator above draws its table only once during initial execution, on the last bar. This improves script performance and is recommended because a table only displays its last state. Tables are thus useful for displaying annotations or general information that won’t change during execution, like selected settings, release notes, misconfigurations, etc.

The following example script displays labels for the start and end of each daily trading session. As such, it supports only intraday data and does not display any labels on a “1D” timeframe or higher. The script displays a single-cell table if [timeframe.isdwm](https://www.tradingview.com/pine-script-reference/v6/#var_timeframe.isdwm) is true, to notify users of this information:

## Tables (cont. 2)

```
//@version=6
indicator("Timeframe warning table demo", overlay = true, max_labels_count = 500, behind_chart = false)

// Input for the trading session (e.g., "0930-1600" for US stocks regular hours)
sessionInput = input.session("0930-1600", "Trading Session")

// Display `warningTable` on last bar if the chart timeframe is not intraday.
if barstate.islastconfirmedhistory and timeframe.isdwm
    //@variable A single-cell `table` that inform users about the unsupported timeframe.
    var table warningTable = table.new(position.middle_center, 1, 1, color.yellow)
    warningTable.cell(0, 0,
         "Warning: This indicator supports only intraday timeframes.\n Switch to a lower timeframe to see output.",
         text_size = size.large)

// Plot a label at the opening price when the session starts
if timeframe.isintraday and na(time("", sessionInput)[1]) and not na(time("", sessionInput))
    label.new(bar_index, open, "Session Open: " + str.tostring(open, "#.##"), yloc = yloc.abovebar,
      color = color.green, style = label.style_label_down)

// Plot a label at the closing price on the last bar of the session
if timeframe.isintraday and not na(time("", sessionInput)[1]) and na(time("", sessionInput))
    label.new(bar_index[1], close[1], "Session Close: " + str.tostring(close[1], "#.##"), yloc = yloc.belowbar,
      color = color.red, style = label.style_label_up)
```

Note that:
- Using a table in this case ensures that users clearly see the warning, because it appears directly in the chart pane regardless of how their chart is scaled.

Lastly, a table’s organized format and fixed pane positions also makes it useful for debugging scripts. See the [Tables](by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md) section of the [Debugging](by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md) page for more details.

[

Next

#### Backgrounds](/pine-script-docs/visuals/backgrounds)

## On this page[

- Introduction](#introduction)[
- Script-wide visual settings](#script-wide-visual-settings)[
- overlay](#overlay)[
- scale](#scale)[
- behind_chart](#behind_chart)[
- Changing settings](#changing-settings)[
- Plot visuals](#plot-visuals)[
- Display in other locations](#display-in-other-locations)[
- External uses: exports, alerts, and more](#external-uses-exports-alerts-and-more)[
- Limitations](#limitations)[
- Drawing visuals](#drawing-visuals)[
- Display and customization](#display-and-customization)[
- Limitations](#limitations-1)[
- Z-index](#z-index)[
- When to use](#when-to-use)[
- plot()](#plot)[
- plotshape() and plotchar()](#plotshape-and-plotchar)[
- plotarrow()](#plotarrow)[
- plotbar() and plotcandle()](#plotbar-and-plotcandle)[
- Horizontal levels](#horizontal-levels)[
- Background and bar coloring](#background-and-bar-coloring)[
- Fills](#fills)[
- Lines and polylines](#lines-and-polylines)[
- Linefills](#linefills)[
- Boxes](#boxes)[
- Labels](#labels)[
- Tables](#tables)
