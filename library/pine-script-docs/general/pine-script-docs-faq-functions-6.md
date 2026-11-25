---
title: "Functions: What does nz() do?"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/faq/functions
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Functions: What does nz() do?."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-faq-functions.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-functions-5.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-functions-7.md
---

# Functions

> Source: https://www.tradingview.com/pine-script-docs/faq/functions · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Functions: What does nz() do?.

## What does nz() do?

The [nz()](https://www.tradingview.com/pine-script-reference/v6/#fun_nz) function replaces any [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) values with zero, or with a user-defined value if the replacement argument is specified. This function helps to prevent [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) values from interfering with calculations.

The following example script shows an exaggerated failure as a result of a single [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) value. The barRangeRaw variable is [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) only once, on the first bar, because it references a bar that does not exist, using the history-referencing operator. The alternative variable barRangeWithNz uses [nz()](https://www.tradingview.com/pine-script-reference/v6/#fun_nz) to prevent an [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) value from ever occurring.

The dependentCalculation variable takes one of these values and uses it to calculate a crude average of the bar range. If the input to this calculation is ever [na](https://www.tradingview.com/pine-script-reference/v6/#var_na), the series will be [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) forever after that.

Choose between the two values for bar range using the input setting, and the range either displays or not. In the latter case, the Data Window shows that the value of dependentCalculation is ϴ, meaning [na](https://www.tradingview.com/pine-script-reference/v6/#var_na).

## What does nz() do? (cont. 1)

```
//@version=6
indicator("`na` values on first bar demo")

bool useNzInput = input.bool(true, "Use `nz` to ensure value is never na")

// This variable is na on the first bar.
float barRangeRaw = close - close[1]
// This variable is never na.
float barRangeWithNz = close - nz(close[1], open)
// Choose the value to use based on the input
float barRange = useNzInput ? barRangeWithNz : barRangeRaw

// Perform a calculation that depends on the barRange
var float dependentCalculation = 0
dependentCalculation := ((dependentCalculation + barRange)/2)
// Plot the results
plot(dependentCalculation, title="Average Bar Range")
```

The [nz()](https://www.tradingview.com/pine-script-reference/v6/#fun_nz) function is also useful to protect against any potential divide-by-zero errors. It guarantees a return value even when an equation unintentionally features a zero in the denominator. Consider the following code snippet that intentionally creates a divide-by-zero scenario by setting the denominator to zero. Without the [nz()](https://www.tradingview.com/pine-script-reference/v6/#fun_nz) function, this expression would return [na](https://www.tradingview.com/pine-script-reference/v6/#var_na), instead of zero:

```
float dbzTest = nz(close / (close - close))
```

[

Previous

#### Data structures](/pine-script-docs/faq/data-structures)[

Next

#### Indicators](/pine-script-docs/faq/indicators)
