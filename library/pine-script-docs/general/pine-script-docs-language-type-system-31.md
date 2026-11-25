---
title: "Type system: ​na​ value (cont. 5)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/type-system
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Type system: ​na​ value (cont. 5)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-type-system-30.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-type-system-32.md
---

# Type system

> Source: https://www.tradingview.com/pine-script-docs/language/type-system · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Type system: ​na​ value (cont. 5).

## ​na​ value (cont. 5)

```
//@version=6
indicator("Persistent `na` result demo", overlay = true)

//@variable A variable intended to store the chart's all-time high as of the current bar, with an initial value of `na`.
var float allTimeHigh = na

// Compare the current `allTimeHigh` and `high` values, and update the `allTimeHigh` with the maximum.
// This line does not assign the current all-time high to the variable; the value remains `na` on *every bar*.
// The `math.max()` function cannot compare undefined values, so it returns `na` if at least one argument is `na`.
allTimeHigh := math.max(allTimeHigh, high)

plot(allTimeHigh)
```

To fix this script’s behavior and enable it to calculate the chart’s all-time high as intended, we must stop the script from passing an [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) value to the [math.max()](https://www.tradingview.com/pine-script-reference/v6/#fun_math.max) call. In the version below, we included the expression nz(allTimeHigh, high) as the first argument in the function call. Now, on any execution where the allTimeHigh value is [na](https://www.tradingview.com/pine-script-reference/v6/#var_na), the script replaces it with the value of [high](https://www.tradingview.com/pine-script-reference/v6/#var_high), preventing [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) values from persisting in the calculation:

```
//@version=6
indicator("Replaced `na` demo", overlay = true)

//@variable Stores the chart's all-time high value as of the current bar.
var float allTimeHigh = na

// The `nz()` call in this line replaces `allTimeHigh` with `high` when the variable's value is `na`. Now, the
// `math.max()` function never receives an `na` argument, so the `na` result no longer persists.
allTimeHigh := math.max(nz(allTimeHigh, high), high)

plot(allTimeHigh)
```

## ​na​ value (cont. 6)

Note that:
- An alternative way to fix this script’s behavior is to initialize the allTimeHigh variable using the value of [high](https://www.tradingview.com/pine-script-reference/v6/#var_high). The fix works in this case because the script does not use [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) later in its calculations.

NoteSome built-in functions automatically ignore [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) values in their calculations, preventing them from continuously returning [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) results in most cases. For example, [ta.max()](https://www.tradingview.com/pine-script-reference/v6/#fun_ta.max) calculates the all-time high of a series without considering [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) values. Check the “Remarks” section of a function’s entry in the [Reference Manual](https://www.tradingview.com/pine-script-reference/v6/) to confirm whether it ignores [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) in its calculations.
