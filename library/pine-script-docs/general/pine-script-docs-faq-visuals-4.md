---
title: "Visuals: Using lines (cont. 2)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/faq/visuals
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Visuals: Using lines (cont. 2)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-faq-visuals.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-visuals-3.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-visuals-5.md
---

# Visuals

> Source: https://www.tradingview.com/pine-script-docs/faq/visuals · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Visuals: Using lines (cont. 2).

## Using lines (cont. 2)

Note that:
- This script creates custom pivots using a combination of a lookback similar to that used in [Williams Fractals](https://www.tradingview.com/support/solutions/43000591663-williams-fractal/) and price confirmation. Potential pivots require a candle in the counter-trend direction followed by a candle in the trend direction in order to confirm. This means that the candle on which pivots confirm cannot be predicted, unlike Williams pivots.
- Because the pivot is an arbitrary number of bars back from the confirming candle, we cannot plot circles to highlight the pivots, as we did for the script example in the previous section.
- We use an [enum](by-subject/pine-script-docs/general/pine-script-docs-language-enums.md) to store the state of the pivot confirmation process. This, together with a set of explicit rules for changing the state, forms a simple [state machine](https://en.wikipedia.org/wiki/Finite-state_machine). Such constructs can be easier to debug than maintaining and resetting multiple persistent global variables that depend on each other.
- Scripts can create only a certain number of lines. The limit is set by the max_lines_count parameter of the [indicator()](https://www.tradingview.com/pine-script-reference/v6/#fun_indicator) or [strategy()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy) declaration. The default is 50, and the maximum is 500 per script.

## How can I plot a line with gaps?

Scripts can plot lines with gaps on specific bars by setting the argument of either the series parameter or color parameter of the [plot()](https://www.tradingview.com/pine-script-reference/v6/#fun_plot) function to [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) for some bars.

Note that this is different to plotting dashed lines using linestyle = plot.linestyle_dashed in the [plot()](https://www.tradingview.com/pine-script-reference/v6/#fun_plot) call, which plots a line with gaps at regular intervals that do not correspond to particular bars.

Using [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) values for the color or series enables scripts to omit a plot on an arbitrary selection of bars. These two methods have different effects:
- An [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) color value omits the plotted line from the most recent bar with a non-na value to the first bar with an [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) value. The size of the gap is equal to the number of consecutive bars with [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) values.
- An [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) series value omits the plot point for each bar with an [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) value, effectively increasing the size of the gap by one bar.

The following example script shows the effect of these two methods. It plots two straight lines above the chart bars, one using each method. At a configurable interval, the series or color argument is [na](https://www.tradingview.com/pine-script-reference/v6/#var_na), and the background color changes for that bar.

## How can I plot a line with gaps? (cont. 1)

```
//@version=6
indicator("Lines with gaps demo", "", true)

var float lowerPlot = na, var float upperPlot = na
bool change = bar_index % input.int(5, minval = 2, title = "Bar interval") == 0
float atr = ta.atr(14)

if change
    lowerPlot := high + atr
    upperPlot := high + (1.5 * atr)

plot(lowerPlot, "Plot with Varying Color", color = change ? na : color.red, linewidth = 2, style = plot.style_line)
plot(change ? na : upperPlot, "Plot with Varying Series", color = color.blue, linewidth = 2, style = plot.style_linebr)
bgcolor(change ? color.new(color.gray, 80) : na)
```

Note that:
- The style for the plot with [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) series values must be plot.style_linebr in order to show gaps. The default value of plot.style_line fills in the gaps.
