---
title: "Fills: ​plot()​ and ​hline()​ fills (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/visuals/fills
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Fills: ​plot()​ and ​hline()​ fills (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-fills.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-fills-3.md
---

# Fills

> Source: https://www.tradingview.com/pine-script-docs/visuals/fills · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Fills: ​plot()​ and ​hline()​ fills (cont. 1).

## ​plot()​ and ​hline()​ fills (cont. 1)

```
//@version=6
indicator("Example 1")

// Assign "plot" IDs to the `p1`, `p2`, and `p3` variables.
p1 = plot(math.sin(high), "Sine of `high`")
p2 = plot(math.cos(low), "Cosine of `low`")
p3 = plot(math.sin(close), "Sine of `close`")
// Fill the space between `p1` and `p2` with 90% transparent red.
fill(p1, p3, color.new(color.red, 90), "`p1`-`p3` fill")
// Fill the space between `p2` and `p3` with 90% transparent blue.
fill(p2, p3, color.new(color.blue, 90), "`p2`-`p3` fill")

// Assign "hline" IDs to the `h1`, `h2`, and `h3` variables.
h1 = hline(0, "First level")
h2 = hline(1.0, "Second level")
h3 = hline(0.5, "Third level")
h4 = hline(1.5, "Fourth level")
// Fill the space between `h1` and `h2` with 90% transparent yellow.
fill(h1, h2, color.new(color.yellow, 90), "`h1`-`h2` fill")
// Fill the space between `h3` and `h4` with 90% transparent lime.
fill(h3, h4, color.new(color.lime, 90), "`h3`-`h4` fill")
```

It’s important to note that the [fill()](https://www.tradingview.com/pine-script-reference/v6/#fun_fill) function requires either two “plot” IDs or two “hline” IDs. One cannot mix and match these types in the function call. Consequently, programmers will sometimes need to use [plot()](https://www.tradingview.com/pine-script-reference/v6/#fun_plot) where they otherwise might have used [hline()](https://www.tradingview.com/pine-script-reference/v6/#fun_hline) if they want to fill the space between a consistent level and a fluctuating series.

## ​plot()​ and ​hline()​ fills (cont. 2)

For example, this script calculates an oscillator based on the percentage distance between the chart’s [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) price and the 10-bar moving average from a [ta.sma()](https://www.tradingview.com/pine-script-reference/v6/#fun_ta.sma) call, then plots it on the chart pane. In this case, we wanted to fill the area between the oscillator and zero. Although we can display the zero level with [hline()](https://www.tradingview.com/pine-script-reference/v6/#fun_hline) since its value does not change, we cannot pass a “plot” and “hline” ID to the [fill()](https://www.tradingview.com/pine-script-reference/v6/#fun_fill) function. Therefore, we must use a [plot()](https://www.tradingview.com/pine-script-reference/v6/#fun_plot) call for the level to allow the script to fill the space:

```
//@version=6
indicator("Example 2")

//@variable The 10-bar moving average of `close` prices.
float ma = ta.sma(close, 10)
//@variable The distance from the `ma` to the `close` price, as a percentage of the `ma`.
float oscillator = 100 * (ma - close) / ma

//@variable The ID of the `oscillator` plot for use in the `fill()` function.
oscPlotID = plot(oscillator, "Oscillator")
//@variable The ID of the zero level plot for use in the `fill()` function.
//          Requires a "plot" ID since the `fill()` function can't use "plot" and "hline" IDs at the same time.
zeroPlotID = plot(0, "Zero level", color.silver, 1, plot.style_circles)

// Filll the space between the `oscPlotID` and `zeroPlotID` with 90% transparent blue.
fill(oscPlotID, zeroPlotID, color.new(color.blue, 90), "Oscillator fill")
```
