---
title: "Execution model: Executions on historical bars (cont. 5)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/execution-model
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Execution model: Executions on historical bars (cont. 5)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-execution-model-9.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-execution-model-11.md
---

# Execution model

> Source: https://www.tradingview.com/pine-script-docs/language/execution-model · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Execution model: Executions on historical bars (cont. 5).

## Executions on historical bars (cont. 5)

Note that:
- The //@variable comment above the sma declaration is an [annotation](by-subject/pine-script-docs/general/pine-script-docs-language-script-structure.md) that documents the variable in the code. The Pine Editor displays the comment in a pop-up window when the user hovers the mouse pointer over the variable.

During each execution, the script also initializes a plotColor variable of the “color” type. The script uses a [ternary operation](by-subject/pine-script-docs/general/pine-script-docs-language-operators.md) that compares the current sma value to sma[1] – the last committed value for sma as of the previous bar – to determine the plotColor variable’s assigned value. If the current sma value is higher than the last committed value, the plotColor value is [color.green](https://www.tradingview.com/pine-script-reference/v6/#const_color.green). Otherwise, it is [color.red](https://www.tradingview.com/pine-script-reference/v6/#const_color.red):

```
//@variable Is `color.green` if the `sma` value is above the value on the previous bar; `color.red` otherwise.
color plotColor = sma > sma[1] ? color.green : color.red
```

In contrast to the variables above, the script does not initialize the executionNum variable on every execution. Instead, initialization happens only once – on the first bar – because the variable declaration is in the global scope and uses the [varip](https://www.tradingview.com/pine-script-reference/v6/#kw_varip) keyword. Once initialized, the variable persists across all subsequent bars and the ticks within those bars. Only the reassignment or compound assignment [operators](by-subject/pine-script-docs/general/pine-script-docs-language-operators.md) can change its value:

```
//@variable Tracks the current execution number, where 0 represents the first execution.
varip int executionNum = -1
```

## Executions on historical bars (cont. 6)

The code following the executionNum declaration uses the addition assignment operator ([+=](https://www.tradingview.com/pine-script-reference/v6/#op_+=)) to increase the variable’s value by one on each new execution. Starting from -1, the value increases to 0 on the first execution after initialization, then 1 on the second, and so on:

```
// Add 1 to the `executionNum` value.
executionNum += 1
```

The script evaluates the [plot()](https://www.tradingview.com/pine-script-reference/v6/#fun_plot) and [bgcolor()](https://www.tradingview.com/pine-script-reference/v6/#fun_bgcolor) calls on every execution. Each [plot()](https://www.tradingview.com/pine-script-reference/v6/#fun_plot) call creates a new point on a line plot at the bar’s location on the time axis. The [bgcolor()](https://www.tradingview.com/pine-script-reference/v6/#fun_bgcolor) call creates a background color for the bar based on a ternary expression. The background is translucent orange if [barstate.ishistory](https://www.tradingview.com/pine-script-reference/v6/#var_barstate.ishistory) is true. Otherwise, it is [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) (no color):

```
// Display the `sma` as a line plot on the main chart pane, colored by the `plotColor`.
plot(sma, "SMA", plotColor, 3, force_overlay = true)

// Display the `executionNum` and `bar_index` series in a separate pane.
plot(executionNum, "Execution number", color.purple, 5)
plot(bar_index,    "Bar index",        color.aqua,   2)

// Highlight the chart's background in translucent orange when `barstate.ishistory` is `true`.
bgcolor(barstate.ishistory ? color.new(color.orange, 70) : na, title = "Historical highlight", force_overlay = true)
```
