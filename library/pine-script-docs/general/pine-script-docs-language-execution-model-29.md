---
title: "Execution model: Time series (cont. 9)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/execution-model
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Execution model: Time series (cont. 9)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-execution-model-28.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-execution-model-30.md
---

# Execution model

> Source: https://www.tradingview.com/pine-script-docs/language/execution-model · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Execution model: Time series (cont. 9).

## Time series (cont. 9)

```
//@version=6
indicator("Manual buffer sizing demo", overlay = true)

// @variable The historical offset for retrieving past values from the `close` series.
//           If the bar is historical, the offset is 100. Otherwise, the offset is 150.
int offset = barstate.ishistory ? 100 : 150

// Set the size of the `close` historical buffer to include 150 past values, ensuring the script has exactly
// the amount of history that it requires on realtime bars.
max_bars_back(close, 150)

// @variable The value of `close` from `offset` bars back.
//           This code no longer causes an error when it executes on a realtime bar, because the historical
//           buffer has an appropriate size defined in advance.
float pastClose = close[offset]

// Plot the `pastClose` series.
plot(pastClose, "Past `close`", chart.fg_color, 3)

// Highlight the background of all realtime bars in orange.
bgcolor(barstate.isrealtime ? color.new(color.orange, 70) : na, title = "Realtime highlight")
```

TipManually setting historical buffer sizes can also improve a script’s resource efficiency in some cases. As explained above, the runtime system restarts a script to recalculate its buffers if any historical reference exceeds a buffer’s limit after the first 244 bars. This process increases the script’s loading time and memory use. Setting the appropriate buffer size in advance with [max_bars_back()](https://www.tradingview.com/pine-script-reference/v6/#fun_max_bars_back) prevents the script from restarting for buffer calculations. See the [Minimizing historical buffer calculations](by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization.md) section of the [Profiling and optimization](by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization.md) page for more information.

#### Time series in scopes

## Time series (cont. 10)

The scope of a variable or expression refers to the part of the script where it is defined and accessible in the code. Every script has one global scope and zero or more local scopes.

All variables and expressions in a script that are outside [user-defined functions](by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions.md) or [methods](by-subject/pine-script-docs/general/pine-script-docs-language-methods.md), [conditional structures](by-subject/pine-script-docs/general/pine-script-docs-language-conditional-structures.md), [loops](by-subject/pine-script-docs/general/pine-script-docs-language-loops.md), and [user-defined type](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) or [enum type](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) declarations belong to the global scope. The script evaluates variables and expressions from this scope once for every execution across bars and ticks in the dataset.

All functions, methods, conditional structures, and loops create their own local scopes. The variables and expressions defined within a local scope belong exclusively to that scope. In contrast to the global scope, a script does not always evaluate a local scope once per execution; the script might evaluate the scope zero, one, or several times per execution, depending on its logic.

For the runtime system to commit data from a variable or expression and queue that data into a [historical buffer](by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md) on any bar, a script must evaluate the scope of that code once when it executes on the bar’s closing tick. If the script does not evaluate the scope, the runtime system cannot add new data to the historical buffer. Similarly, if the script evaluates the scope repeatedly within a loop, the historical buffer cannot store series data for each separate iteration, because each entry in the time series corresponds to a single bar.
