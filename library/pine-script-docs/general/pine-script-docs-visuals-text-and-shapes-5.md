---
title: "Text and shapes: ​plotarrow()​"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/visuals/text-and-shapes
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Text and shapes: ​plotarrow()​."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-text-and-shapes.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-text-and-shapes-4.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-text-and-shapes-6.md
---

# Text and shapes

> Source: https://www.tradingview.com/pine-script-docs/visuals/text-and-shapes · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Text and shapes: ​plotarrow()​.

## ​plotarrow()​

The [plotarrow()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotarrow) function displays up or down arrows of variable length, based on the relative value of the series used in the function's first argument. It has the following syntax:

```

plotarrow(series, title, colorup, colordown, offset, minheight, maxheight, editable, show_last, display, format, precision, force_overlay) → void
```

See the Reference Manual entry for [plotarrow()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotarrow) for details on its parameters.

The series parameter in [plotarrow()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotarrow) is not a “series bool” as in [plotchar()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotchar) and [plotshape()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotshape); it is a “series int/float” and there's more to it than a simple true or false value determining when the arrows are plotted. This is the logic governing how the argument supplied to series affects the behavior of [plotarrow()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotarrow):
- series > 0: An up arrow is displayed, the length of which will be proportional to the relative value of the series on that bar in relation to other series values.
- series < 0: A down arrow is displayed, proportionally-sized using the same rules.
- series == 0 or na(series): No arrow is displayed.

The maximum and minimum possible sizes for the arrows (in pixels) can be controlled using the minheight and maxheight parameters.

Here is a simple script illustrating how [plotarrow()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotarrow) works:

```
//@version=6
indicator("", "", true)
body = close - open
plotarrow(body, colorup = color.teal, colordown = color.orange)
```

Note how the height of arrows is proportional to the relative size of the bar bodies.

## ​plotarrow()​ (cont. 1)

You can use any series to plot the arrows. Here we use the value of the “Chaikin Oscillator” to control the location and size of the arrows:

```
//@version=6
indicator("Chaikin Oscillator Arrows", overlay = true)
fastLengthInput = input.int(3,  minval = 1)
slowLengthInput = input.int(10, minval = 1)
osc = ta.ema(ta.accdist, fastLengthInput) - ta.ema(ta.accdist, slowLengthInput)
plotarrow(osc)
```

Note that we display the actual “Chaikin Oscillator” in a pane below the chart, so you can see what values are used to determine the position and size of the arrows.
