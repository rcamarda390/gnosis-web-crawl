---
title: "Execution model: Executions on historical bars (cont. 3)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/execution-model
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Execution model: Executions on historical bars (cont. 3)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-execution-model-8.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-execution-model-10.md
---

# Execution model

> Source: https://www.tradingview.com/pine-script-docs/language/execution-model · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Execution model: Executions on historical bars (cont. 3).

## Executions on historical bars (cont. 3)

```
//@version=6
indicator("Executions on historical bars demo")

//@variable The average of the latest 20 `close` values.
float sma = ta.sma(close, 20)

//@variable Is `color.green` if the `sma` value is above the value on the previous bar; `color.red` otherwise.
color plotColor = sma > sma[1] ? color.green : color.red

//@variable Tracks the current execution number, where 0 represents the first execution.
varip int executionNum = -1
// Add 1 to the `executionNum` value.
executionNum += 1

// Display the `sma` as a line plot on the main chart pane, colored by the `plotColor`.
plot(sma, "SMA", plotColor, 3, force_overlay = true)

// Display the `executionNum` and `bar_index` series in a separate pane.
plot(executionNum, "Execution number", color.purple, 5)
plot(bar_index,    "Bar index",        color.aqua,   2)

// Highlight the chart's background in translucent orange when `barstate.ishistory` is `true`.
bgcolor(barstate.ishistory ? color.new(color.orange, 70) : na, title = "Historical highlight", force_overlay = true)
```

The statements and expressions in this source code might appear static at first glance. However, they have dynamic behavior across bars because the system executes the script repeatedly – once for each successive data point. Below, we inspect the code step by step to explain how the script works during its historical executions.

The [indicator()](https://www.tradingview.com/pine-script-reference/v6/#fun_indicator) call at the top of the code is a [declaration statement](by-subject/pine-script-docs/general/pine-script-docs-language-script-structure.md) that defines the script’s type and properties once, at compile time. This statement does not execute as the script runs on the dataset:

```
indicator("Executions on historical bars demo")
```

## Executions on historical bars (cont. 4)

Before each script execution on a bar, the runtime system updates the built-in [bar_index](https://www.tradingview.com/pine-script-reference/v6/#var_bar_index) and [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) variables required in the calculations. The [bar_index](https://www.tradingview.com/pine-script-reference/v6/#var_bar_index) value is the bar’s global time series index, where 0 represents the first bar, 1 represents the second, and so on. The [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) variable holds the bar’s latest price. For historical bars, its value is the final price at the bar’s closing time.

Each time that the script executes, it declares and initializes a global sma variable of the “float” [type](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md). This [variable declaration](by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md) happens on every execution because the code line does not specify a [declaration mode](by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md). The variable’s assigned value is the result of a [ta.sma()](https://www.tradingview.com/pine-script-reference/v6/#fun_ta.sma) function call. The call returns the average of the latest 20 [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) values as of the current bar, or [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) if fewer than 20 bars are available. After the execution ends, the system commits the new value of sma to the [time series](by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md):

```
//@variable The average of the latest 20 `close` values.
float sma = ta.sma(close, 20)
```
