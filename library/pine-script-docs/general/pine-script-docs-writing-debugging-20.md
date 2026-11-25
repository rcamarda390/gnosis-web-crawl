---
title: "Debugging: Plotting and coloring conditions (cont. 2)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/writing/debugging
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Debugging: Plotting and coloring conditions (cont. 2)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-debugging-19.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-debugging-21.md
---

# Debugging

> Source: https://www.tradingview.com/pine-script-docs/writing/debugging · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Debugging: Plotting and coloring conditions (cont. 2).

## Plotting and coloring conditions (cont. 2)

Note that:
- The plot*() functions that display text or shapes on the chart – [plotshape()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotshape), [plotchar()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotchar), and [plotarrow()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotarrow) – do not display data in the price scale.
- The [plotshape()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotshape) call uses crossUnder as its series argument. The chart pane shows a shape at the top when the condition occurs. The status line and Data Window show 1 when the series is true and 0 when it is false.
- The [plotchar()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotchar) call plots the result of a ternary expression that returns the rsi when crossUnder is true and [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) otherwise. It shows the character U+2930 at the rsi location when the expression does not evaluate to [na](https://www.tradingview.com/pine-script-reference/v6/#var_na). Because the series argument is a “float” value, the number in the status line and Data Window represents that value directly.
- The [bgcolor()](https://www.tradingview.com/pine-script-reference/v6/#fun_bgcolor) call highlights the chart’s background when crossUnder is true, but it does not display information in the status line or Data Window.

## Plotting and coloring conditions (cont. 3)

The [plotshape()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotshape) and [plotchar()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotchar) functions have a text parameter that adds “const string” text to the plotted shapes/characters. When debugging multiple global conditions, it is often helpful to call these functions with text arguments to label each condition for simple on-chart inspection. The arguments can contain the newline character (\n [escape sequence](by-subject/pine-script-docs/general/pine-script-docs-concepts-strings.md)), allowing scripts to plot multiple shapes in identical locations with non-overlapping text.

Let’s explore a debugging example using this approach. The script below calculates an RSI and its median over lengthInput bars. Then, it creates five singular conditions and uses them to form a compound condition. The script plots the rsi and median values with the plot() function, and it colors the background with [bgcolor()](https://www.tradingview.com/pine-script-reference/v6/#fun_bgcolor) when the compoundCondition is true:
