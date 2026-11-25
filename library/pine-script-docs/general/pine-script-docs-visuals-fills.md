---
title: "Fills"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/visuals/fills
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Fills."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-fills-2.md
---

# Fills

> Source: https://www.tradingview.com/pine-script-docs/visuals/fills · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Fills.

## Introduction

Some of Pine Script’s visual outputs, including [plots](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), [hlines](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), [lines](by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md), [boxes](by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md), and [polylines](by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md), allow one to fill the chart space they occupy with colors. Three different mechanisms facilitate filling the space between such outputs:
- The [fill()](https://www.tradingview.com/pine-script-reference/v6/#fun_fill) function fills the space between two plots from [plot()](https://www.tradingview.com/pine-script-reference/v6/#fun_plot) calls or two horizontal lines (hlines) from [hline()](https://www.tradingview.com/pine-script-reference/v6/#fun_hline) calls with a specified color.
- Objects of the [linefill](https://www.tradingview.com/pine-script-reference/v6/#type_linefill) type fill the space between [line](https://www.tradingview.com/pine-script-reference/v6/#type_line) instances created with [line.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_line.new).
- Other drawing types, namely [boxes](by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md) and [polylines](by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md), have built-in properties that allow the drawings to fill the visual spaces they occupy.

## ​plot()​ and ​hline()​ fills

The [fill()](https://www.tradingview.com/pine-script-reference/v6/#fun_fill) function fills the space between two plots or horizontal lines. It has the following two signatures:

```

fill(plot1, plot2, color, title, editable, show_last, fillgaps) → void

fill(hline1, hline2, color, title, editable, fillgaps) → void
```

The plot1, plot2, hline1, and hline2 parameters accept [plot](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) or [hline](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) IDs returned by [plot()](https://www.tradingview.com/pine-script-reference/v6/#fun_plot) and [hline()](https://www.tradingview.com/pine-script-reference/v6/#fun_hline) function calls. The [fill()](https://www.tradingview.com/pine-script-reference/v6/#fun_fill) function is the only built-in that can use these IDs.

This simple example demonstrates how the [fill()](https://www.tradingview.com/pine-script-reference/v6/#fun_fill) function works with [plot and hline](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) IDs. It calls [plot()](https://www.tradingview.com/pine-script-reference/v6/#fun_plot) and [hline()](https://www.tradingview.com/pine-script-reference/v6/#fun_hline) three times to display arbitrary values on the chart. Each of these calls returns an ID, which the script assigns to variables for use in the [fill()](https://www.tradingview.com/pine-script-reference/v6/#fun_fill) function. The values of p1, p2, and p3 are “plot” IDs, whereas h1, h2, and h3 reference “hline” IDs:
