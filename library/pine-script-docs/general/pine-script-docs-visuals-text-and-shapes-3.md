---
title: "Text and shapes: Introduction (cont. 5)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/visuals/text-and-shapes
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Text and shapes: Introduction (cont. 5)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-text-and-shapes.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-text-and-shapes-2.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-text-and-shapes-4.md
---

# Text and shapes

> Source: https://www.tradingview.com/pine-script-docs/visuals/text-and-shapes · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Text and shapes: Introduction (cont. 5).

## Introduction (cont. 5)

Note that:
- The method used to display each text string is shown with the text, except for the lime up arrows displayed using [plotchar()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotchar), as it can only display one character.
- Label and table calls can be inserted in conditional structures to control when their are executed, whereas [plotchar()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotchar) and [plotshape()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotshape) cannot. Their conditional plotting must be controlled using their first argument, which is a “series bool” whose true or false value determines when the text is displayed.
- Numeric values displayed in the table and labels is first converted to a string using [str.tostring()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.tostring).
- We use the + operator to concatenate string components.
- [plotshape()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotshape) is designed to display a shape with accompanying text. Its size parameter controls the size of the shape, not of the text. We use [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) for its color argument so that the shape is not visible.
- Contrary to other texts, the table text will not move as you scroll or scale the chart.
- Some text strings contain the 🠇 Unicode arrow (U+1F807).
- Some text strings contain the \n sequence that represents a new line.

## ​plotchar()​

This function is useful to display a single character on bars. It has the following syntax:

```

plotchar(series, title, char, location, color, offset, text, textcolor, editable, size, show_last, display, format, precision, force_overlay) → void
```

See the Reference Manual entry for [plotchar()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotchar) for details on its parameters.

As explained in the [Plotting without affecting the scale](by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md) section of our page on [Debugging](by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md), the function can be used to display and inspect values in the Data Window or in the indicator values displayed to the right of the script's name on the chart:

```
//@version=6
indicator("", "", true)
plotchar(bar_index, "Bar index", "", location.top)
```

Note that:
- The cursor is on the chart's last bar.
- The value of [bar_index](https://www.tradingview.com/pine-script-reference/v6/#var_bar_index) on that bar is displayed in indicator values (1) and in the Data Window (2).
- We use [location.top](https://www.tradingview.com/pine-script-reference/v6/#const_location.top) because the default [location.abovebar](https://www.tradingview.com/pine-script-reference/v6/#const_location.abovebar) will put the price into play in the script's scale, which will often interfere with other plots.

[plotchar()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotchar) also works well to identify specific points on the chart or to validate that conditions are true when we expect them to be. This example displays an up arrow under bars where [close](https://www.tradingview.com/pine-script-reference/v6/#var_close), [high](https://www.tradingview.com/pine-script-reference/v6/#var_high) and [volume](https://www.tradingview.com/pine-script-reference/v6/#var_volume) have all been rising for two bars:
