---
title: "Plots: Color control"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/visuals/plots
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Plots: Color control."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-plots.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-plots-7.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-plots-9.md
---

# Plots

> Source: https://www.tradingview.com/pine-script-docs/visuals/plots · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Plots: Color control.

## Color control

The [Conditional coloring](by-subject/pine-script-docs/general/pine-script-docs-visuals-colors.md) section of the [Colors](by-subject/pine-script-docs/general/pine-script-docs-visuals-colors.md) page discusses color control for plots. We’ll look here at a few examples.

The value of the color parameter in [plot()](https://www.tradingview.com/pine-script-reference/v6/#fun_plot) can be a constant, such as one of the built-in [constant colors](by-subject/pine-script-docs/general/pine-script-docs-visuals-colors.md) or a [color literal](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md). In Pine Script, the qualified type of such colors is called “const color” (see the [Type system](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) page). They are known at compile time:

```
//@version=6
indicator("", "", true)
plot(close, color = color.gray)
```

The color of a plot can also be determined using information that is only known when the script begins execution on the first historical bar of a chart (bar zero, i.e., bar_index == 0 or barstate.isfirst == true), as will be the case when the information needed to determine a color depends on the chart the script is running on. Here, we calculate a plot color using the [syminfo.type](https://www.tradingview.com/pine-script-reference/v6/#var_syminfo.type) built-in variable, which returns the type of the chart’s symbol. The qualified type of plotColor in this case will be “simple color”:

```
//@version=6
indicator("", "", true)
plotColor = switch syminfo.type
    "stock"     => color.purple
    "futures"   => color.red
    "index"     => color.gray
    "forex"     => color.fuchsia
    "crypto"    => color.lime
    "fund"      => color.orange
    "dr"        => color.aqua
    "cfd"       => color.blue
plot(close, color = plotColor)
printTable(txt) => var table t = table.new(position.middle_right, 1, 1), table.cell(t, 0, 0, txt, bgcolor = color.yellow)
printTable(syminfo.type)
```

Plot colors can also be chosen through a script’s inputs. In this case, the lineColorInput variable is of the “input color” type:

## Color control (cont. 1)

```
//@version=6
indicator("", "", true)
color lineColorInput  = input(#1848CC, "Line color")
plot(close, color = lineColorInput)
```

Finally, plot colors can also be dynamic values, i.e., calculated values that can change on each bar. These values are of the “series color” type:

```
//@version=6
indicator("", "", true)
plotColor = close >= open ? color.lime : color.red
plot(close, color = plotColor)
```

When plotting pivot levels, one common requirement is to avoid plotting level transitions. Using [lines](by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md) is one alternative, but you can also use [plot()](https://www.tradingview.com/pine-script-reference/v6/#fun_plot) like this:

```
//@version=6
indicator("Pivot plots", "", true)
pivotHigh = fixnan(ta.pivothigh(3,3))
plot(pivotHigh, "High pivot", ta.change(pivotHigh) != 0 ? na : color.olive, 3)
plotchar(ta.change(pivotHigh), "ta.change(pivotHigh)", "•", location.top, size = size.small)
```
