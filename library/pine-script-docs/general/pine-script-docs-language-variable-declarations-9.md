---
title: "Variable declarations: Using an underscore as an identifier"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/variable-declarations
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Variable declarations: Using an underscore as an identifier."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations-8.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations-10.md
---

# Variable declarations

> Source: https://www.tradingview.com/pine-script-docs/language/variable-declarations · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Variable declarations: Using an underscore as an identifier.

## Using an underscore as an identifier

Scripts can declare variables using a single underscore (_) as the identifier to mark those variables as unused. A script cannot access data from any variables named _ or use those variables in other expressions or statements after their declaration. Programmers can write any number of _ variable declarations anywhere in a script, including multiple times in the same [scope](by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md).

This behavior is useful in cases where a function call returns a [tuple](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) of multiple values, but the script requires only some of those values in its calculations. Rather than specifying unique names for all the unused variables from a [tuple declaration](by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md), programmers can discard those variables by using _ as the name for each one.

For example, the following script calculates the highest and lowest prices across the chart’s visible bars. It imports the [VisibleChart](https://www.tradingview.com/script/j7vCseM2-VisibleChart/) library from PineCoders and calls the library’s ohlcv() function to perform the calculation. The call returns a tuple of five values: the visible chart range’s open, high, low, close, and cumulative volume. However, our script requires only the high and low. Instead of specifying unique names for all the unused variables, we use _ as each unused variable’s identifier:

## Using an underscore as an identifier (cont. 1)

```
//@version=6
indicator("Underscores in tuple declarations demo", overlay = true)

// Import version 5 of the `VisibleChart` library from PineCoders.
import PineCoders/VisibleChart/5 as visChart

// Declare a tuple of variables for all values returned by the imported `ohlcv()` function.
// This function returns five values in the following order: open, high, low, close, and cumulative volume.
// We require only the high and low, so we use `_` to discard the other returned values.
[_, visibleHigh, visibleLow, _, _] = visChart.ohlcv()

// Plot the values of the `visibleHigh` and `visibleLow` variables on the chart.
plot(visibleHigh, "Visible high", color.green, 3)
plot(visibleLow,  "Visible low",  color.red,   3)
```

Programmers also occasionally use _ when writing a [loop](by-subject/pine-script-docs/general/pine-script-docs-language-loops.md) whose calculations do not require the variables declared in the loop’s header. For example, the script below calculates the sum of 20 pseudorandom values from [math.random()](https://www.tradingview.com/pine-script-reference/v6/#fun_math.random) calls using a [for](https://www.tradingview.com/pine-script-reference/v6/#kw_for) loop. The calculation does not require the loop’s counter variable, so we used _ as the variable’s name to mark it as unused:

```
//@version=6
indicator("Underscores for loop variables demo")

//@variable Stores a pseudorandom value from a Bates distribution.
float sample = 0.0

// Calculate the sum of 20 `math.random()` values in a `for` loop.
// The calculation does not require the counter variable from the loop's header, so we set its identifier to `_`.
for _ = 1 to 20
    sample += math.random()

// Divide by 20 to calculate the final sample.
sample /= 20

// Plot the resulting value.
plot(sample, "Pseudorandom sample")
```

## Using an underscore as an identifier (cont. 2)

Note that:
- The [+=](https://www.tradingview.com/pine-script-reference/v6/#op_+=) and [/=](https://www.tradingview.com/pine-script-reference/v6/#op_/=) operators in this script reassign the value of the sample variable after initialization. See the [Variable reassignment](by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md) section to learn more.
