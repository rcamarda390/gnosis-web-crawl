---
title: "Plots: Levels (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/visuals/plots
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Plots: Levels (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-plots.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-plots-9.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-plots-11.md
---

# Plots

> Source: https://www.tradingview.com/pine-script-docs/visuals/plots · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Plots: Levels (cont. 1).

## Levels (cont. 1)

Note that:
- The zero level is plotted using [plot.style_circles](https://www.tradingview.com/pine-script-reference/v6/#const_plot.style_circles).
- The 100 levels are plotted using a conditional value that only plots every second bar. In order to prevent the [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) values from being bridged, we use the [plot.style_linebr](https://www.tradingview.com/pine-script-reference/v6/#const_plot.style_linebr) line style.
- The 200 levels are plotted using trackprice = true to plot a distinct pattern of small squares that extends the full width of the script’s visual space. The show_last = 1 in there displays only the last plotted value, which would appear as a one-bar straight line if the next trick wasn’t also used: the offset = -99999 pushes that one-bar segment far away in the past so that it is never visible.
- The 300 levels are plotted using a continuous line, but a lighter transparency is used to make them less prominent.

## Offsets

The offset parameter specifies the number of bars into the past or future that a script plots a given series. By default, a plot’s offset is zero, so each plot point aligns with its bar. Negative offsets display plots on bars before the current bar, while positive offsets display them on future bars.

For example, this script plots two [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) series. It displays the values in the red series five bars to the left because its offset argument is negative, while displaying the values in the green series five bars to the right because its offset is positive:

```
//@version=6
indicator("", "", true)
plot(close, "Offset of -5 (in the past)",   color = color.red, offset = -5)
plot(close, "Offset of +5 (in the future)", color = color.lime, offset = 5)
```

Note that:
- The argument for the offset parameter cannot be of type “series”; it must be a “simple” value, which does not change during script execution.

## Plot count limit

Each script is limited to a maximum plot count of 64. All plot*() calls and [alertcondition()](https://www.tradingview.com/pine-script-reference/v6/#fun_alertcondition) calls count towards the plot count of a script. Depending on the complexity of the plot and its arguments, certain calls count as more than one plot in the total plot count.

For example, a [plot()](https://www.tradingview.com/pine-script-reference/v6/#fun_plot) call counts as one plot in the total plot count if it uses a “const color” argument for its color parameter, because the color is known at compile time:

```
plot(close, color = color.green)
```

A [plot()](https://www.tradingview.com/pine-script-reference/v6/#fun_plot) call counts as two plots in the total plot count if it uses a stronger [qualified type](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) for its color argument, such as any one of the following, because the resulting color is dynamic:

```
plot(close, color = syminfo.mintick > 0.0001 ? color.green : color.red) //🠆 "simple color"
plot(close, color = input.color(color.purple)) //🠆 "input color"
plot(close, color = close > open ? color.green : color.red) //🠆 "series color"
plot(close, color = color.new(color.silver, close > open ? 40 : 0)) //🠆 "series color"
```

See the [Plot limits](by-subject/pine-script-docs/general/pine-script-docs-writing-limitations.md) section of the [Limitations](by-subject/pine-script-docs/general/pine-script-docs-writing-limitations.md) page for more information.
