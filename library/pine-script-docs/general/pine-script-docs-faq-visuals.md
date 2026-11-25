---
title: "Visuals"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/faq/visuals
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Visuals."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-faq-visuals-2.md
---

# Visuals

> Source: https://www.tradingview.com/pine-script-docs/faq/visuals · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Visuals.

## Why can’t I use a plot in an ​if​ or ​for​ statement?

In Pine Script®, scripts cannot place [plot()](https://www.tradingview.com/pine-script-reference/v6/#fun_plot) calls directly within [if](https://www.tradingview.com/pine-script-reference/v6/#kw_if) or [for](https://www.tradingview.com/pine-script-reference/v6/#kw_for) statements – or in any other [local scopes](by-subject/pine-script-docs/general/pine-script-docs-faq-programming.md). The compiler needs to know about all plots during script compilation.

However, scripts can plot values conditionally, by changing the series or color of the plot.

Our example script plots two [ALMA](https://www.tradingview.com/support/solutions/43000594683/) moving averages only when the shorter average is below the longer one. It fills between the two averages on every bar, but the fill color is [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) unless the shorter average is above or equal to the longer one.

```
//@version=6
indicator("Conditional plot example", "", true)

// Calculate two ALMAs.
float ma1 = ta.alma(close, 21,  0.85, 6)
float ma2 = ta.alma(close, 50,  0.85, 6)

// Calculate whether the MAs are in bullish or bearish order.
var bool areBullCrossed = false
if ma1 > ma2
    areBullCrossed := true
else
    areBullCrossed := false

// Plot the MAs to the Data Window for use in the fill.
p1 = plot(ma1, "MA 1: Conditional fill", display = display.data_window, editable = false)
p2 = plot(ma2, "MA 2: Conditional fill", display = display.data_window, editable = false)

// Fill the MAs with color only when the MAs are in bullish order.
fill(p1, p2, areBullCrossed ? color.aqua : na)

// Plot the MAs only when they are in bearish order.
plot(not areBullCrossed ? ma1 : na, "MA 1: Conditional plot", color.fuchsia, 3, plot.style_linebr)
plot(not areBullCrossed ? ma2 : na, "MA 2: Conditional plot", color.new(color.fuchsia, 70), 5, plot.style_linebr)
```

## Why can’t I use a plot in an ​if​ or ​for​ statement? (cont. 1)

Note that:
- The script updates the Boolean variable that describes whether the moving averages are in bullish order – and thereby controls the plots and fill – in a local scope. However, the script declares it in the global scope so that the [fill()](https://www.tradingview.com/pine-script-reference/v6/#fun_fill) and [plot()](https://www.tradingview.com/pine-script-reference/v6/#fun_plot) calls can use it.
- The moving averages are each plotted twice. The plots that display in the Data Window must be assigned to variables so that the [fill()](https://www.tradingview.com/pine-script-reference/v6/#fun_fill) function call can reference them. The [fill()](https://www.tradingview.com/pine-script-reference/v6/#fun_fill) function cannot use the later plots, which display on the chart, because they have [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) values when the fill color is not [na](https://www.tradingview.com/pine-script-reference/v6/#var_na).
- We use plot.style_linebr as the argument for the style parameter of the [plot()](https://www.tradingview.com/pine-script-reference/v6/#fun_plot) function so that the plot does not span bars with an [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) plot value.

## Can I plot diagonals between two points on the chart?

Scripts can plot diagonal lines between two points on a chart by using plots or line objects.
