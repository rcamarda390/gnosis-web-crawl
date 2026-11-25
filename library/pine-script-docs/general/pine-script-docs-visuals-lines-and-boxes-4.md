---
title: "Lines and boxes: Creating lines (cont. 2)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/visuals/lines-and-boxes
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Lines and boxes: Creating lines (cont. 2)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes-3.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes-5.md
---

# Lines and boxes

> Source: https://www.tradingview.com/pine-script-docs/visuals/lines-and-boxes · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Lines and boxes: Creating lines (cont. 2).

## Creating lines (cont. 2)

Controls the width of the line, in pixels. The default value is 1.

force_overlay

If true, the drawing will display on the main chart pane, even when the script occupies a separate pane. Optional. The default is false.

The example below demonstrates how one can draw lines in their simplest form. This script draws a new vertical line connecting the [open](https://www.tradingview.com/pine-script-reference/v6/#var_open) and [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) prices at the horizontal center of each chart bar:

```
//@version=6
indicator("Creating lines demo", overlay = true)

//@variable The `chart.point` for the start of the line. Contains `index` and `time` information.
firstPoint = chart.point.now(open)
//@variable The `chart.point` for the end of the line. Contains `index` and `time` information.
secondPoint = chart.point.now(close)

// Draw a basic line with a `width` of 5 connecting the `firstPoint` to the `secondPoint`.
// This line uses the `index` field from each point for its x-coordinates.
line.new(firstPoint, secondPoint, width = 5)

// Color the background on the unconfirmed bar.
bgcolor(barstate.isconfirmed ? na : color.new(color.orange, 70), title = "Unconfirmed bar highlight")
```

## Creating lines (cont. 3)

Note that:
- If the firstPoint and secondPoint reference identical coordinates, the script will not display a line since there is no distance between them to draw. However, the line ID will still exist.
- The script will only display approximately the last 50 lines on the chart, as it does not have a specified max_lines_count in the [indicator()](https://www.tradingview.com/pine-script-reference/v6/#fun_indicator) function call. Line drawings persist on the chart until deleted using [line.delete()](https://www.tradingview.com/pine-script-reference/v6/#fun_line.delete) or removed by the garbage collector.
- The script redraws the line on the open chart bar (i.e., the bar with an orange background highlight) until it closes. After the bar closes, it will no longer update the drawing.

Let's look at a more involved example. This script uses the previous bar's [hl2](https://www.tradingview.com/pine-script-reference/v6/#var_hl2) price and the current bar's [high](https://www.tradingview.com/pine-script-reference/v6/#var_high) and [low](https://www.tradingview.com/pine-script-reference/v6/#var_low) prices to draw a fan with a user-specified number of lines projecting a range of hypothetical price values for the following chart bar. It calls [line.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_line.new) within a [for](by-subject/pine-script-docs/general/pine-script-docs-language-loops.md) loop to create linesPerBar lines on each bar:
