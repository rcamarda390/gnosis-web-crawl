---
title: "Backgrounds: Backgrounds (continued 3)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/visuals/backgrounds
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Backgrounds: Backgrounds (continued 3)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-backgrounds.md
---

# Backgrounds

> Source: https://www.tradingview.com/pine-script-docs/visuals/backgrounds · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Backgrounds: Backgrounds (continued 3).

## Backgrounds (continued 3)

Note that:
- We use the [ta.cci()](https://www.tradingview.com/pine-script-reference/v6/#fun_ta%7Bdot%7Dcci) built-in function to calculate the indicator value.
- We use the [ta.percentrank()](https://www.tradingview.com/pine-script-reference/v6/#ta.percentrank) built-in function to calculate myCCIPosition, i.e., the percentage of past myCCI values in the last 100 bars that are below the current value of myCCI.
- To calculate the gradient, we use two different calls of the [color.from_gradient()](https://www.tradingview.com/pine-script-reference/v6/#fun_color%7Bdot%7Dfrom_gradient) built-in: one for the bull gradient when myCCIPosition is in the 50-100% range, which means that more past values are below its current value, and another for the bear gradient when myCCIPosition is in the 0-49.99% range, which means that more past values are above it.
- We provide inputs so the user can change the bull/bear colors, and we place both color input widgets on the same line using inline = "1" in both [input.color()](https://www.tradingview.com/pine-script-reference/v6/#fun_input%7Bdot%7Dcolor) calls.
- We plot the CCI signal using two [plot()](https://www.tradingview.com/pine-script-reference/v6/#fun_plot) calls to achieve the best contrast over the busy background: the first plot is a 3-pixel wide white background, the second [plot()](https://www.tradingview.com/pine-script-reference/v6/#fun_plot) call plots the thin, 1-pixel wide black line.

See the [Colors](by-subject/pine-script-docs/general/pine-script-docs-visuals-colors.md) page for more examples of backgrounds.

 [

Previous

####   Overview  ](/pine-script-docs/visuals/overview) [

Next

####  Bar coloring   ](/pine-script-docs/visuals/bar-coloring)
