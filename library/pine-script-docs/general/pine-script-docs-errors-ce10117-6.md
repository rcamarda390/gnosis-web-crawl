---
title: "pine-script-docs errors--CE10117: Reducing identical expressions and functions (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/errors/CE10117
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use pine-script-docs errors--CE10117: Reducing identical expressions and functions (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-errors-ce10117.md
  - by-subject/pine-script-docs/general/pine-script-docs-errors-ce10117-5.md
  - by-subject/pine-script-docs/general/pine-script-docs-errors-ce10117-7.md
---

# pine-script-docs errors--CE10117

> Source: https://www.tradingview.com/pine-script-docs/errors/CE10117 · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use pine-script-docs errors--CE10117: Reducing identical expressions and functions (cont. 1).

## Reducing identical expressions and functions (cont. 1)

```
//@version=6
indicator("Identical expressions demo")

//@function Calculates the percentage of positive values in the `source` series over a specified length.
posPercent(float source, int length) =>
    float posSum = math.sum(source > 0 ? 1 : 0, length)
    float result = 100 * posSum / length

// Plot the result of the same `posPercent()` call seven times.
plot(posPercent((close - open) / (high - low), 10), color = color.red,    linewidth = 7)
plot(posPercent((close - open) / (high - low), 10), color = color.orange, linewidth = 6)
plot(posPercent((close - open) / (high - low), 10), color = color.yellow, linewidth = 5)
plot(posPercent((close - open) / (high - low), 10), color = color.green,  linewidth = 4)
plot(posPercent((close - open) / (high - low), 10), color = color.teal,   linewidth = 3)
plot(posPercent((close - open) / (high - low), 10), color = color.blue,   linewidth = 2)
plot(posPercent((close - open) / (high - low), 10), color = color.purple, linewidth = 1)
```

As the compiler translates the script, it verifies that all seven posPercent() expressions use identical [value-type](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) arguments, perform operations in the same order, and return the same result. It then restructures the script to execute only one call to the function and reuse the result in all the [plot()](https://www.tradingview.com/pine-script-reference/v6/#fun_plot) calls. Therefore, the script has the same IL translation as the following script, which assigns one posPercent() call to a single variable and plots the variable’s value seven times:

## Reducing identical expressions and functions (cont. 2)

```
//@version=6
indicator("Identical expressions demo")

//@function Calculates the percentage of `source` values that are positive over a specified length.
posPercent(float source, int length) =>
    float posSum = math.sum(source > 0 ? 1 : 0, length)
    float result = 100 * posSum / length

//@variable The percentage of positive body-to-wick ratios over 10 bars.
float percentPositive = posPercent((close - open) / (high - low), 10)

// Plot the `percentPositive` value seven times.
plot(percentPositive, color = color.red,    linewidth = 7)
plot(percentPositive, color = color.orange, linewidth = 6)
plot(percentPositive, color = color.yellow, linewidth = 5)
plot(percentPositive, color = color.green,  linewidth = 4)
plot(percentPositive, color = color.teal,   linewidth = 3)
plot(percentPositive, color = color.blue,   linewidth = 2)
plot(percentPositive, color = color.purple, linewidth = 1)
```

Similar to the above, if the compiler identifies [user-defined functions](by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions.md) or [methods](by-subject/pine-script-docs/general/pine-script-docs-language-methods.md) that are structurally identical, have the same parameter types, and consistently return matching results when passed the same arguments, it automatically removes the duplicate function definitions from the translated code rather than including tokens for each one, when possible. The compiled script then treats each call to a duplicate function as an alias for a call to the first function. Therefore, manually removing such duplicate functions from the code does not typically affect the compiled script’s size.
