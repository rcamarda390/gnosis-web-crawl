---
title: "Visuals: How can I use colors in my indicator plots? (cont. 3)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/faq/visuals
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Visuals: How can I use colors in my indicator plots? (cont. 3)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-faq-visuals.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-visuals-9.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-visuals-11.md
---

# Visuals

> Source: https://www.tradingview.com/pine-script-docs/faq/visuals · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Visuals: How can I use colors in my indicator plots? (cont. 3).

## How can I use colors in my indicator plots? (cont. 3)

Note that:
- TSI and signal plots use distinct colors for each plot, with different colors for rising and falling values.
- We implement horizontal lines to demarcate overbought and oversold zones and fill between them with a color gradient. This gives the areas an appearance of scaled severity as the plots travel through them.
- We fill between the signal line and the overbought and oversold levels with another gradient if the plot exceeds either, to further emphasize potential irregularities.
- The script uses the [plotcandle()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotcandle) function to create bordered column bars painted in bullish or bearish hues based on the trend’s direction, serving as a visually distinct histogram that depicts the distance between the TSI and signal line.
- We use a four-color fill between the TSI and signal line to clarify trend direction and changes in trend. For instance, an upward trend with a declining TSI features a distinct color from the general rising trend hue.

## How do I make my indicator plot in the main chart pane?

By default, new scripts display in a separate pane. To make a script display in the main chart pane instead, use overlay = true in the [strategy()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy) or [indicator()](https://www.tradingview.com/pine-script-reference/v6/#fun_indicator) declaration statement:

```
indicator("My Script", overlay = true)
```

The default value of the overlay parameter is false. If a programmer changes the value of the overlay parameter after an indicator was already added to the chart, they need to remove the indicator and add it to the chart again for the change to take effect.

Note that users of an indicator can move scripts from a separate pane to the chart pane and vice-versa using the “Move to” option from the “More” script menu, regardless of the value of the overlay parameter.

## How can I plot vertical lines on a chart?

Scripts can plot vertical lines in three main ways:
- Drawing lines
- Plotting histograms
- Coloring the background

## By drawing lines

Advatages of drawing vertical lines include that lines can be drawn on past or future bars. Each script can draw up to a maximum of 500 lines. If a script draws a line that has both its x coordinates at the same bar, different y coordinates, and extends in both directions, the line is vertical. The following example script draws vertical lines every 10 bars:

```
//@version=6
indicator("Vertical line demo", overlay = true, max_lines_count = 500)
float atr = ta.atr(5)
if bar_index % 10 == 0
    line.new(bar_index, open, bar_index, open + atr, extend = extend.both, color = color.silver)
```

## By plotting histograms

Histogram plots that join a very large number and a very low number appear as vertical lines. Advantages of using histogram plots include that there is no limit on the number of lines. With this method, unlike using line drawings, the user must right-click the price scale and select “Scale price chart only” to avoid distorting the chart vertically. Scripts can plot histograms, like all types of plot, only on the bar where the script is executing or at a fixed offset.

The following example script plots a very large number, 10e20, every 10 bars, and sets the base of the histogram to its negative value:

```
//@version=6
indicator("Histogram demo", overlay = true)
plot(bar_index % 10 == 0 ? 10e20 : na, "vLine", color.silver, 1, plot.style_histogram, histbase = -10e20)
```
