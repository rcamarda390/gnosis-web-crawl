---
title: "Chart information: Chart type and color (cont. 2)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/chart-information
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Chart information: Chart type and color (cont. 2)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-chart-information.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-chart-information-18.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-chart-information-20.md
---

# Chart information

> Source: https://www.tradingview.com/pine-script-docs/concepts/chart-information · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Chart information: Chart type and color (cont. 2).

## Chart type and color (cont. 2)

```
//@version=6
strategy("`chart.is_standard` demo", overlay = true, behind_chart = false)

// Calculate two moving averages for the cross signal.
float ma1 = ta.sma(close, 10)
float ma2 = ta.sma(close, 20)

if chart.is_standard
    // This logic executes only on standard charts, preventing misleading trade data on non-standard charts.

    // Close any short position and open a new long position if the first MA crosses over the second MA.
    if ta.crossover(ma1, ma2)
        strategy.entry("Buy", strategy.long)
    // Close any long position and open a new short position if the first MA crosses under the second MA.
    if ta.crossunder(ma1, ma2)
        strategy.entry("Sell", strategy.short)

// Plot the moving averages on the chart.
plot(ma1, "Fast MA", color.orange, 2)
plot(ma2, "Slow MA", color.blue, 3)

// Color the background translucent red if the chart is not a standard type.
bgcolor(not chart.is_standard ? color.new(color.red, 60) : na, title = "Non-standard chart highlight")

```

Note that:
- An alternative way to avoid misleading trade prices on Heikin Ashi charts is to include fill_orders_on_standard_ohlc = true in the [strategy()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy) declaration statement. This argument configures the broker emulator to fill orders using standard chart prices by default. See the [Strategies](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) page to learn more about strategy scripts.

## Chart type and color (cont. 3)

The chart namespace also features the following variables that store “input color” values based on the background color defined in the chart’s settings:
- [chart.bg_color](https://www.tradingview.com/pine-script-reference/v6/#var_chart.bg_color): Stores the value of the chart’s background color, as defined by the “Background” inputs in the “Canvas” tab of the chart’s settings.
- [chart.fg_color](https://www.tradingview.com/pine-script-reference/v6/#var_chart.fg_color): Stores a grayscale color that provides high contrast with most chart background colors. For dark backgrounds, the color is #dbdbdb. For light backgrounds, the color is #0f0f0f.

The following script creates a single-cell [table](by-subject/pine-script-docs/general/pine-script-docs-visuals-tables.md) to indicate whether the chart’s background is light or dark, based on the value of [chart.fg_color](https://www.tradingview.com/pine-script-reference/v6/#var_chart.fg_color). If the value is #0f0f0f, the table’s text states that the background is considered light. Otherwise, it states that the background is considered dark. The script colors the table’s background using the foreground color, and it sets the text color using the value of [chart.bg_color](https://www.tradingview.com/pine-script-reference/v6/#var_chart.bg_color). The script also sets the table’s frame color using the middle value of a [gradient](by-subject/pine-script-docs/general/pine-script-docs-visuals-colors.md) from the background color to the foreground color:

## Chart type and color (cont. 4)

```
//@version=6
indicator("`chart.bg_color` and `chart.fg_color` demo")

if barstate.isfirst
    //@variable The color from the midpoint of a gradient using the chart's background and foreground colors.
    color middleColor = color.from_gradient(0.5, 0, 1, chart.bg_color, chart.fg_color)
    //@variable References a table with `chart.fg_color` as the background color and `middleColor` as the frame color.
    table displayTable = table.new(position.middle_center, 1, 1, chart.fg_color, middleColor, 2)

    //@variable Is `true` if the chart's foreground color is `#0f0f0f`, indicating a light background.
    bool isLight = chart.fg_color == #0f0f0f
    //@variable A string indicating whether the chart's background is considered light or dark.
    string displayText = "The chart's background is considered " + (isLight ? "light." : "dark.")
    // Initialize the table's cell to display the string's text colored using the chart's background color.
    displayTable.cell(0, 0, displayText, text_color = chart.bg_color, text_size = 30)

```

[

Previous

#### Bar states](/pine-script-docs/concepts/bar-states)[

Next

#### Inputs](/pine-script-docs/concepts/inputs)
