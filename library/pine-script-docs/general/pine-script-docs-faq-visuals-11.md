---
title: "Visuals: By coloring the background"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/faq/visuals
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Visuals: By coloring the background."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-faq-visuals.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-visuals-10.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-visuals-12.md
---

# Visuals

> Source: https://www.tradingview.com/pine-script-docs/faq/visuals · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Visuals: By coloring the background.

## By coloring the background

Coloring the background for a single bar displays as a vertical line. Advantages of this method include simplicity, no limit on the number of lines, and no need to adjust the price scale. Disadvantages include no control of the width of the line – it is always exactly one bar wide, and the width scales with the number of bars that display on the chart. Scripts can change background color only on the bar on which the script is currently executing; offsetting the change is not possible.

```
//@version=6
indicator("Background color demo", overlay = true)
bgcolor(bar_index % 10 == 0 ? chart.fg_color : na)
```

## How can I toggle hline() levels on and off?

Scripts can toggle the display of horizontal levels plotted using [hline()](https://www.tradingview.com/pine-script-reference/v6/#fun_hline) in several ways. Conditionally setting the argument of the price or color parameter to [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) shows or hides the level in a similar way that setting the series or color to [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) does for plotted lines, as described in the entry [How do I plot a line using start/stop criteria?](by-subject/pine-script-docs/general/pine-script-docs-faq-visuals.md) above.

NoteUnlike the series and color parameters of the plot.*() functions, the price and color parameters of the [hline()](https://www.tradingview.com/pine-script-reference/v6/#fun_hline) function require “input” or “const” values. Therefore, the function cannot dynamically show or hide its displayed value on each bar. Users can toggle horizontal levels only by using inputs.

Additionally, the display parameter of the [hline()](https://www.tradingview.com/pine-script-reference/v6/#fun_hline) function can take an input value as its argument. This parameter controls where the line displays.

The following example script demonstrates all of these methods:

```
//@version=6
indicator("Toggle `hline()` using `na` values", overlay = false)

bool showHlineInput1 = input.bool(true, "Show line 1")
h1 = hline(price = showHlineInput1 ? 70 : na, color = chart.fg_color)

bool showHlineInput2 = input.bool(true, "Show line 2")
h2 = hline(price = 50, color = showHlineInput2 ? chart.fg_color : color(na))

bool showHlineInput3 = input.bool(true, "Show line 3")
h3 = hline(price = 30, color = chart.fg_color, display = showHlineInput3 ? display.all : display.none)
```

## How can I draw lines or labels into the future?

Individual plotted lines and shapes cannot be drawn into the future – only the entire series can be offset. By contrast, scripts can extend any drawn lines or boxes, or position drawn labels, at an arbitrary distance beyond the last data point. There are two ways to achieve this: using [bar_index](https://www.tradingview.com/pine-script-reference/v6/#var_bar_index) and using [xloc.bar_time](https://www.tradingview.com/pine-script-reference/v6/#var_xloc.bar_time).
