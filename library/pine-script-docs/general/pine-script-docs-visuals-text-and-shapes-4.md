---
title: "Text and shapes: ​plotchar()​ (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/visuals/text-and-shapes
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Text and shapes: ​plotchar()​ (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-text-and-shapes.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-text-and-shapes-3.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-text-and-shapes-5.md
---

# Text and shapes

> Source: https://www.tradingview.com/pine-script-docs/visuals/text-and-shapes · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Text and shapes: ​plotchar()​ (cont. 1).

## ​plotchar()​ (cont. 1)

```
//@version=6
indicator("", "", true)
bool longSignal = ta.rising(close, 2) and ta.rising(high, 2) and (na(volume) or ta.rising(volume, 2))
plotchar(longSignal, "Long", "▲", location.belowbar, color = na(volume) ? color.gray : color.blue, size = size.tiny)
```

Note that:
- We use (na(volume) or ta.rising(volume, 2)) so our script will work on symbols without [volume](https://www.tradingview.com/pine-script-reference/v6/#var_volume) data. If we did not make provisions for when there is no [volume](https://www.tradingview.com/pine-script-reference/v6/#var_volume) data, which is what na(volume) does by being true when there is no volume, the longSignal variable's value would never be true because ta.rising(volume, 2) yields false in those cases.
- We display the arrow in gray when there is no volume, to remind us that all three base conditions are not being met.
- Because [plotchar()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotchar) is now displaying a character on the chart, we use size = size.tiny to control its size.
- We have adapted the location argument to display the character under bars.

If you don't mind plotting only circles, you could also use [plot()](https://www.tradingview.com/pine-script-reference/v6/#fun_plot) to achieve a similar effect:

```
//@version=6
indicator("", "", true)
longSignal = ta.rising(close, 2) and ta.rising(high, 2) and (na(volume) or ta.rising(volume, 2))
plot(longSignal ? low - ta.tr : na, "Long", color.blue, 2, plot.style_circles)
```

This method has the inconvenience that, since there is no relative positioning mechanism with [plot()](https://www.tradingview.com/pine-script-reference/v6/#fun_plot) one must shift the circles down using something like [ta.tr](https://www.tradingview.com/pine-script-reference/v6/#var_ta.tr) (the bar's “True Range”):

## ​plotshape()​

This function is useful to display pre-defined shapes and/or text on bars. It has the following syntax:

```

plotshape(series, title, style, location, color, offset, text, textcolor, editable, size, show_last, display, format, precision, force_overlay) → void
```

See the Reference Manual entry for [plotshape()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotshape) for details on its parameters.

Let's use the function to achieve more or less the same result as with our second example of the previous section:

```
//@version=6
indicator("", "", true)
longSignal = ta.rising(close, 2) and ta.rising(high, 2) and (na(volume) or ta.rising(volume, 2))
plotshape(longSignal, "Long", shape.arrowup, location.belowbar)
```

Note that here, rather than using an arrow character, we are using the shape.arrowup argument for the style parameter.

It is possible to use different [plotshape()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotshape) calls to superimpose text on bars. You need to use the newline character sequence, \n. The newline needs to be the last one in the string for text going up, and the first one when you are plotting under the bar and text is going down:

```
//@version=6
indicator("Lift text", "", true)
plotshape(true, "", shape.arrowup,   location.abovebar, color.green,  text = "A")
plotshape(true, "", shape.arrowup,   location.abovebar, color.lime,   text = "B\n")
plotshape(true, "", shape.arrowdown, location.belowbar, color.red,    text = "C")
plotshape(true, "", shape.arrowdown, location.belowbar, color.maroon, text = "​\nD")
```

The available shapes you can use with the style parameter are:

## ​plotshape()​ (cont. 1)

|  Argument |  Shape |  With Text |  Argument |  Shape |  With Text |
|  shape.xcross |   |   |  shape.arrowup |   |   |
|  shape.cross |   |   |  shape.arrowdown |   |   |
|  shape.circle |   |   |  shape.square |   |   |
|  shape.triangleup |   |   |  shape.diamond |   |   |
|  shape.triangledown |   |   |  shape.labelup |   |   |
|  shape.flag |   |   |  shape.labeldown |   |   |
