---
title: "Debugging: Plots and chart colors"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/writing/debugging
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Debugging: Plots and chart colors."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-debugging-14.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-debugging-16.md
---

# Debugging

> Source: https://www.tradingview.com/pine-script-docs/writing/debugging · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Debugging: Plots and chart colors.

## Plots and chart colors

The built-in plot*() functions display results from a value’s series in up to four locations: the chart pane, the script’s status line, the Data Window, and the price scale. Programmers often use these output functions as a quick way to display the history of a script’s numeric values, conditions, and colors. Two other functions, [bgcolor()](https://www.tradingview.com/pine-script-reference/v6/#fun_bgcolor) and [barcolor()](https://www.tradingview.com/pine-script-reference/v6/#fun_barcolor), color a chart pane’s background and the main chart’s bars or candles. Although not as versatile as other output functions, they offer a quick way to display conditions and colors on the chart.

All these functions, especially [plot()](https://www.tradingview.com/pine-script-reference/v6/#fun_plot), [plotchar()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotchar), and [plotshape()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotshape), can serve as helpful tools for debugging a script’s calculations and logic. For instance, the outputs of a single [plot()](https://www.tradingview.com/pine-script-reference/v6/#fun_plot) call can show the complete available history of a script’s series on the chart and provide information for any bar in other locations.

## Plots and chart colors (cont. 1)

Before using plots or chart colors for debugging, it is important to note the following limitations:
- Unlike [Pine Logs](by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md) or [drawings](by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md), these outputs cannot display results for values that are accessible from local scopes only. Scripts must [extract](by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md) values from local scopes into the global scope to debug them with plots or chart colors.
- The only plot*() functions that can display text on the chart – [plotchar()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotchar) and [plotshape()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotshape) – require “const string” values. Therefore, they cannot display dynamic strings or calculated [string conversions](by-subject/pine-script-docs/general/pine-script-docs-concepts-strings.md) of other types.
- Similar to drawings, plots do not have built-in navigation features. Users must scroll across the chart to find plotted information for specific bars.
- The maximum plot count for any script is 64. Each call to these functions contributes a different number to the total, depending on its arguments. See the [Plot limits](by-subject/pine-script-docs/general/pine-script-docs-writing-limitations.md) section of the [Limitations](by-subject/pine-script-docs/general/pine-script-docs-writing-limitations.md) page to learn more.
