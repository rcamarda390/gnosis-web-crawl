---
title: "Bar coloring"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/visuals/bar-coloring
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Bar coloring."
relates_to:
---

# Bar coloring

> Source: https://www.tradingview.com/pine-script-docs/visuals/bar-coloring · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Bar coloring.

The [barcolor()](https://www.tradingview.com/pine-script-reference/v6/#fun_barcolor) function colors bars on the main chart, regardless of whether the script is running in the main chart pane or a separate pane.

The function’s signature is:

```

barcolor(color, offset, editable, show_last, title, display) → void
```

The coloring can be conditional because the color parameter accepts “series color” arguments.

The following script renders inside and outside bars in different colors:

```
//@version=6
indicator("barcolor example", overlay = true)
isUp = close > open
isDown = close <= open
isOutsideUp = high > high[1] and low < low[1] and isUp
isOutsideDown = high > high[1] and low < low[1] and isDown
isInside = high < high[1] and low > low[1]
barcolor(isInside ? color.yellow : isOutsideUp ? color.aqua : isOutsideDown ? color.purple : na)
```

Note that:
- The [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) value leaves bars as is.
- In the [barcolor()](https://www.tradingview.com/pine-script-reference/v6/#fun_barcolor) call, we use embedded [?:](https://www.tradingview.com/pine-script-reference/v6/#op_%7Bquestion%7D%7Bcolon%7D) ternary operator expressions to select the color.

 [

Previous

####   Backgrounds  ](/pine-script-docs/visuals/backgrounds) [

Next

####  Bar plotting   ](/pine-script-docs/visuals/bar-plotting)
