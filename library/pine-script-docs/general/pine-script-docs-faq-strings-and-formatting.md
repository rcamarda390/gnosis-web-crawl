---
title: "Strings and formatting"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/faq/strings-and-formatting
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Strings and formatting."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-faq-strings-and-formatting-2.md
---

# Strings and formatting

> Source: https://www.tradingview.com/pine-script-docs/faq/strings-and-formatting · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Strings and formatting.

## How can I place text on the chart?

Scripts can display text using the following methods:
- The [plotchar()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotchar) or [plotshape()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotshape) functions for static text, which doesn’t change.
- [Labels](by-subject/pine-script-docs/general/pine-script-docs-visuals-text-and-shapes.md) and [boxes](by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md) for dynamic text, which can vary bar to bar.
- [Tables](by-subject/pine-script-docs/general/pine-script-docs-visuals-tables.md) for more complex text (static or dynamic) that stays in the same region of the chart.

## Plotting text

The [plotchar()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotchar) and [plotshape()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotshape) functions can display fixed text on bars:
- A single [plotchar()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotchar) function call can print a string using the text parameter, but only one character using the char parameter. To plot only the text and not the character, set char to "".
- A [plotshape()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotshape) function call can print a string using the text parameter. To plot only the text and not the shape, set the color (for the shape) to [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) and the textcolor to something visible.

Plots appears on the bar where the script calls the function, by default, but scripts can offset a plot by a dynamic number of bars to the left or right. On the Y axis, the plots appear above/below the bar, at the top/bottom of the chart, or at an arbitrary price level. Scripts can call a [plotchar()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotchar) or [plotshape()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotshape) function on any number of bars and it counts as a single plot towards the [plot limit](by-subject/pine-script-docs/general/pine-script-docs-writing-limitations.md).

When using these functions, the text cannot change during the execution of the script. The text parameter accepts an argument of type “const string”, which means it cannot cannot change from bar to bar and cannot be supplied by an input.

This script, for example, does not compile, because the argument to the text parameter is a “series string”:

## Plotting text (cont. 1)

```
//@version=6
indicator("Plotting text demo: incorrect", overlay = true)
float rsi   = ta.rsi(close, 14)
bool  rsiUp = ta.crossover( rsi, 50)
bool  rsiDn = ta.crossunder(rsi, 50)
string txt = rsiUp ? "RSI\nUp" : rsiDn ? "RSI\nDown" : ""
plotchar(series = rsiUp or rsiDn, title = "Up/Down", char = "R", text = txt, location = location.top, size = size.tiny)
```

To print different text depending on a logical condition, use two function calls and control them using the series parameter. Note that even if the series for one or both of the function calls is never true during a script’s execution, and so no shape, character or text is ever plotted, both functions still count towards the [plot limit](by-subject/pine-script-docs/general/pine-script-docs-writing-limitations.md).

The following script corrects the earlier example, and shows the use of both [plotchar()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotchar) and [plotshape()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotshape) to display text:

```
//@version=6
indicator("Plotting text demo", overlay = true)
float rsi   = ta.rsi(close, 14)
bool  rsiUp = ta.crossover( rsi, 50)
bool  rsiDn = ta.crossunder(rsi, 50)
plotchar( series = rsiUp, title = "Up", char = "▲", location = location.belowbar,
  color = color.lime, text = "RSI\nUp", size = size.tiny)
plotshape(series = rsiDn, title = "Down", style = shape.triangledown, location = location.abovebar,
  color = color.fuchsia, text = "RSI\nDown", size = size.tiny, textcolor = color.fuchsia)
```
