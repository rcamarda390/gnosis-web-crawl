---
title: "Execution model: Time series (cont. 18)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/execution-model
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Execution model: Time series (cont. 18)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-execution-model-32.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-execution-model-34.md
---

# Execution model

> Source: https://www.tradingview.com/pine-script-docs/language/execution-model · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Execution model: Time series (cont. 18).

## Time series (cont. 18)

As shown below, the controlSMA and globalSMA variables have the same value. Both hold the result of the global [ta.sma()](https://www.tradingview.com/pine-script-reference/v6/#fun_ta.sma) call, which executes on every bar. The internal historical buffer for source in that call thus includes committed values for consecutive past bars. In contrast, the localSMA value differs, because the [ta.sma()](https://www.tradingview.com/pine-script-reference/v6/#fun_ta.sma) call for that variable does not execute on every bar. The buffer for that call’s local source series contains only the values from bars with an even [bar_index](https://www.tradingview.com/pine-script-reference/v6/#var_bar_index) value:

## Time series (cont. 19)

```
//@version=6
indicator("`ta.*()` functions in scopes demo", overlay = true, behind_chart = false)

//@variable Is `true` if the `bar_index` is divisible by 2, and `false` otherwise.
bool condition = bar_index % 2 == 0

//@variable The 20-bar moving average of `close` values.
//          This `ta.sma()` call executes in the global scope, so the script evaluates it on every bar.
float controlSMA = ta.sma(close, 20)

// Declare two additional variables to modify later within the `if` structure's scope.
float globalSMA = na
float localSMA  = na

if condition
    // Assign the `controlSMA` value to `globalSMA`. This code does not cause a warning.
    globalSMA := controlSMA

    // Call `ta.sma()` with the same arguments as before within this block and assign the result to `localSMA`.
    // The function call causes a warning, because it does not execute in the global scope.
    // The historical buffers for this `ta.sma()` call contain data only for the bars where `condition` is `true`,
    // thus leading to a *different* result.
    localSMA := ta.sma(close, 20)

// Plot `controlSMA`, `globalSMA`, and `localSMA` for comparison.
plot(controlSMA, "Control SMA", color.blue,   2)
plot(globalSMA,  "Global SMA",  color.purple, 3, style = plot.style_circles)
plot(localSMA,   "Local SMA",   color.gray,   3, style = plot.style_circles)
```

## Time series (cont. 20)

To summarize the behavior of time series in a script’s scopes:
- A script evaluates its global scope once on every execution. After each script execution on a bar’s closing tick, the system commits the data for variables and expressions in the global scope and updates their [historical buffers](by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md). The resulting buffers thus include data for consecutive past bars, ensuring consistent results for operations and functions that rely on past data.
- A script evaluates local scopes zero, one, or several times per execution. The runtime system cannot maintain consistent bar-by-bar historical buffers for scopes that a script does not evaluate on every bar, or for scopes that the script evaluates more than once on a bar’s closing tick. Therefore, using the [ [] ](https://www.tradingview.com/pine-script-reference/v6/#op_%5B%5D) operator on local variables and expressions, or not calling functions that access past data once on each closing tick, can cause unintended results.

Note

Not all built-in functions use past data from historical buffers in their calculations. For example, most functions in the math namespace, excluding [math.sum()](https://www.tradingview.com/pine-script-reference/v6/#fun_math.sum), operate only on the current arguments of the function call. Functions that do not interact with their history in any way do not require special treatment to ensure intended results.

If the use of a function call within a local block does not cause a compiler warning, it is typically safe to use in that block without affecting the result. However, if the warning occurs, it is usually best to move the call to the global scope – outside the operands of the [or](https://www.tradingview.com/pine-script-reference/v6/#kw_or), [and](https://www.tradingview.com/pine-script-reference/v6/#kw_and), or [?:](https://www.tradingview.com/pine-script-reference/v6/#op_?:) operators – to ensure consistent calculations.

[

Next
