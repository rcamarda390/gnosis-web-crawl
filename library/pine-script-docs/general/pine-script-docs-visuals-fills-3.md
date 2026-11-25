---
title: "Fills: ​plot()​ and ​hline()​ fills (cont. 3)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/visuals/fills
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Fills: ​plot()​ and ​hline()​ fills (cont. 3)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-fills.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-fills-2.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-fills-4.md
---

# Fills

> Source: https://www.tradingview.com/pine-script-docs/visuals/fills · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Fills: ​plot()​ and ​hline()​ fills (cont. 3).

## ​plot()​ and ​hline()​ fills (cont. 3)

The color parameter of the [fill()](https://www.tradingview.com/pine-script-reference/v6/#fun_fill) function accepts a “series color” argument, meaning the fill’s color can change across chart bars. For example, this code fills the space between two moving average plots with 90% transparent green or red colors based on whether ma1 is above ma2:

```
//@version=6
indicator("Example 3", overlay = true)

//@variable The 5-bar moving average of `close` prices.
float ma1 = ta.sma(close, 5)
//@variable The 20-bar moving average of `close` prices.
float ma2 = ta.sma(close, 20)

//@variable The 90% transparent color of the space between MA plots. Green if `ma1 > ma2`, red otherwise.
color fillColor = ma1 > ma2 ? color.new(color.green, 90) : color.new(color.red, 90)

//@variable The ID of the `ma1` plot for use in the `fill()` function.
ma1PlotID = plot(ma1, "5-bar SMA")
//@variable The ID of the `ma2` plot for use in the `fill()` function.
ma2PlotID = plot(ma2, "20-bar SMA")

// Fill the space between the `ma1PlotID` and `ma2PlotID` using the `fillColor`.
fill(ma1PlotID, ma2PlotID, fillColor, "SMA plot fill")
```

## Line fills

While the [fill()](https://www.tradingview.com/pine-script-reference/v6/#fun_fill) function allows a script to fill the space between two [plots or hlines](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), it does not work with [line](https://www.tradingview.com/pine-script-reference/v6/#type_line) objects. When a script needs to fill the space between [lines](by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md), it requires a [linefill](https://www.tradingview.com/pine-script-reference/v6/#type_linefill) object created by the [linefill.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_linefill.new) function. The function has the following signature:

```

linefill.new(line1, line2, color) → series linefill
```

The line1 and line2 parameters accept [line](https://www.tradingview.com/pine-script-reference/v6/#type_line) IDs. These IDs determine the chart region that the [linefill](https://www.tradingview.com/pine-script-reference/v6/#type_linefill) object will fill with its specified color. A script can update the color property of a [linefill](https://www.tradingview.com/pine-script-reference/v6/#type_linefill) ID returned by this function by calling [linefill.set_color()](https://www.tradingview.com/pine-script-reference/v6/#fun_linefill.set_color) with the ID as its id argument.

The behavior of linefills depends on the lines they reference. Scripts cannot move linefills directly, as the lines that a linefill uses determine the space it will fill. To retrieve the IDs of the [lines](by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md) referenced by a [linefill](https://www.tradingview.com/pine-script-reference/v6/#type_linefill) object, use the [linefill.get_line1()](https://www.tradingview.com/pine-script-reference/v6/#fun_linefill.get_line1) and [linefill.get_line2()](https://www.tradingview.com/pine-script-reference/v6/#fun_linefill.get_line2) functions.
