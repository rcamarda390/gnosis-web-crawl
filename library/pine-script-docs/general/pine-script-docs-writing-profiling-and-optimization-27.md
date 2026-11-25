---
title: "Profiling and optimization: Reducing drawing updates (cont. 3)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/writing/profiling-and-optimization
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Profiling and optimization: Reducing drawing updates (cont. 3)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization-26.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization-28.md
---

# Profiling and optimization

> Source: https://www.tradingview.com/pine-script-docs/writing/profiling-and-optimization · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Profiling and optimization: Reducing drawing updates (cont. 3).

## Reducing drawing updates (cont. 3)

```
//@version=6
indicator("Reducing drawing updates demo")

//@variable The first offset shown in the paginated table.
int offsetInput = input.int(0, "Page", 0, 249) * 20

//@variable A table that shows the history of RSI values.
var table infoTable = table.new(position.top_right, 2, 21, border_color = chart.fg_color, border_width = 1)
// Initialize the table's cells on the first bar.
if barstate.isfirst
    table.cell(infoTable, 0, 0, "Offset", text_color = chart.fg_color)
    table.cell(infoTable, 1, 0, "RSI", text_color = chart.fg_color)
    for i = 0 to 19
        table.cell(infoTable, 0, i + 1, str.tostring(offsetInput + i))
        table.cell(infoTable, 1, i + 1)

float rsi = ta.rsi(close, 14)

// Update the history shown in the `infoTable` on the last available bar.
if barstate.islast
    for i = 0 to 19
        float historicalRSI = rsi[offsetInput + i]
        table.cell_set_text(infoTable, 1, i + 1, str.tostring(historicalRSI))
        table.cell_set_bgcolor(
             infoTable, 1, i + 1, color.from_gradient(historicalRSI, 30, 70, color.red, color.green)
         )

plot(rsi, "RSI")
```

Note that:
- The script will still update the cells when new realtime updates come in, as users can observe those changes on the chart, unlike the changes that the script used to execute across historical bars.

## Storing calculated values

When a script performs a critical calculation that changes infrequently throughout all executions, one can reduce its runtime by saving the result to a variable declared with the [var](https://www.tradingview.com/pine-script-reference/v6/#kw_var) or [varip](https://www.tradingview.com/pine-script-reference/v6/#kw_varip) keywords and only updating the value if the calculation changes. If the script calculates multiple values excessively, one can store them within [collections](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), [matrices](by-subject/pine-script-docs/general/pine-script-docs-language-matrices.md), and [maps](by-subject/pine-script-docs/general/pine-script-docs-language-maps.md) or [objects](by-subject/pine-script-docs/general/pine-script-docs-language-objects.md) of [user-defined types](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md).

Let's look at an example. This script calculates a weighted moving average with custom weights based on a generalized [window function](https://en.wikipedia.org/wiki/Window_function). The numerator is the sum of weighted [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) values, and the denominator is the sum of the calculated weights. The script uses a [for](https://www.tradingview.com/pine-script-reference/v6/#kw_for) loop that iterates lengthInput times to calculate these sums, then it plots their ratio, i.e., the resulting average:
